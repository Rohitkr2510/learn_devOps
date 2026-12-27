"""Local, single-user workspaces for the published labs."""
import argparse
import contextlib
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import resource
import shutil
import signal
import socket
import subprocess
import sys
import time
import uuid

ROOT = Path(__file__).resolve().parents[1]
BASE = Path(os.environ.get("XDG_STATE_HOME") or Path.home() / ".local/state")
HOME = BASE.resolve() / "learn-devops" / hashlib.sha256(os.fsencode(ROOT)).hexdigest()[:16]
VENV = HOME / "venv"


def catalog():
    modules = {}
    folders = ROOT / "modules"
    for folder in sorted([*folders.glob("[0-9][0-9]-*"), *folders.glob("M[0-9][0-9]-*")]):
        # JSON is a subset of YAML 1.2. No package installation needed for doctor.
        meta = json.loads((folder / "module.yaml").read_text(encoding="utf-8"))
        if not isinstance(meta, dict) or meta.get("id") != folder.name.split("-")[0]:
            raise ValueError(f"Incorrect module id in {folder.name}/module.yaml")
        if meta.get("draft"):
            continue
        key = meta["id"]
        if key in modules or not re.fullmatch(r"0[1-4]|M(?:[0-2][0-9]|3[0-5])", key):
            raise ValueError(f"Duplicate or unsupported lab {key}")
        if not isinstance(meta.get("title"), str) or not isinstance(meta.get("tools"), list) or not all(
            isinstance(tool, str) and re.fullmatch(r"[a-z0-9-]+", tool) for tool in meta["tools"]
        ):
            raise ValueError(f"Invalid title or tools for {key}")
        ports = meta.get("ports")
        if (not isinstance(ports, list) or len(ports) != {"03": 2, "04": 1}.get(key, 0)
                or not all(type(p) is int and 1024 <= p <= 65535 for p in ports)):
            raise ValueError(f"Invalid ports for {key}")
        for field, low, high in (("cpu_seconds", 1, 600), ("memory_mib", 128, 2048),
                                 ("timeout_seconds", 1, 900)):
            if type(meta.get(field)) is not int or not low <= meta[field] <= high:
                raise ValueError(f"Invalid {field} for {key}")
        modules[key] = dict(meta, folder=folder)
    return modules


def environment():
    env = os.environ.copy()
    for key in ("APP_PORT", "PROXY_PORT", "LAB_IMAGE", "COMPOSE_PROJECT_NAME",
                "COMPOSE_FILE", "SMOKE_SUFFIX", "GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
        env.pop(key, None)
    for prefix in (VENV, ROOT / "app/.venv", Path(sys.executable).parent.parent):
        if (prefix / "bin/python3").is_file():
            env["PATH"] = str(prefix / "bin") + os.pathsep + env["PATH"]
            break
    return env


def available(command, env):
    try:
        return subprocess.run(command, env=env, stdout=subprocess.DEVNULL,
                              stderr=subprocess.DEVNULL, timeout=8).returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        return False


def allocate(ports):
    chosen = []
    with contextlib.ExitStack() as stack:
        for preferred in ports:
            sock = stack.enter_context(socket.socket())
            try:
                sock.bind(("127.0.0.1", preferred))
            except OSError:
                sock.bind(("127.0.0.1", 0))
                print(f"[INFO] Port {preferred} unavailable. Using {sock.getsockname()[1]}.")
            chosen.append(sock.getsockname()[1])
    return chosen


def prerequisites(meta, env):
    missing = [t for t in meta["tools"] if not shutil.which(t, path=env["PATH"])]
    if meta["id"] in ("03", "M13", "M32", "M34", "M35") and not available(["python3", "-c", "import fastapi, uvicorn"], env):
        missing.append("FastAPI and Uvicorn (run ./devops setup)")
    if "docker" in meta["tools"] and not missing:
        for args in (["docker", "info"], ["docker", "compose", "version"]):
            if not available(args, env):
                missing.append(" ".join(args))
    return missing


def doctor(modules):
    gib = 1024 ** 3
    try:
        memory = os.sysconf("SC_PHYS_PAGES") * os.sysconf("SC_PAGE_SIZE") / gib
    except (ValueError, OSError):
        memory = 0
        if sys.platform == "darwin":
            memory = int(subprocess.check_output(["sysctl", "-n", "hw.memsize"], timeout=5)) / gib
    free = shutil.disk_usage(HOME).free / gib
    print(f"Python {sys.version.split()[0]} | {os.cpu_count()} logical processors | "
          f"{memory:.2f} GiB memory | {free:.2f} GiB free in session storage")
    if memory < 3.5 or free < 1:
        print("[WARN] Limited or unknown resources. Start with 01 and check free storage.")
    elif memory < 7:
        print("[WARN] Try 01–03 first. Docker was tested with 7.58 GiB.")
    ok = True
    for key, meta in modules.items():
        missing = prerequisites(meta, environment())
        ports = allocate(meta["ports"])
        if missing:
            ok = False
            print(f"[FAIL] {key} needs {', '.join(missing)}. See 00-start-here/03-setup-local.md")
        else:
            print(f"[PASS] {key} {meta['title']} | available ports {ports or 'none required'}")
    return 0 if ok else 1


def limits(meta):
    for kind, value in ((resource.RLIMIT_CPU, meta["cpu_seconds"]),
                        (resource.RLIMIT_AS, meta["memory_mib"] * 1024 ** 2)):
        if kind == resource.RLIMIT_AS and (sys.platform != "linux" or "docker" in meta["tools"]):
            continue
        soft, hard = resource.getrlimit(kind)
        bound = min(x for x in (value, soft, hard) if x != resource.RLIM_INFINITY)
        resource.setrlimit(kind, (bound, bound))


def terminate(proc):
    # Stop the whole process group, including Bash children such as Uvicorn.
    with contextlib.suppress(ProcessLookupError):
        os.killpg(proc.pid, signal.SIGTERM)
        time.sleep(0.5)
        os.killpg(proc.pid, signal.SIGKILL)
    proc.wait()


def run(command, cwd, env, timeout, meta=None, **kwargs):
    proc = subprocess.Popen(command, cwd=cwd, env=env, start_new_session=True, stdin=subprocess.DEVNULL,
                            preexec_fn=(lambda: limits(meta)) if meta else None, **kwargs)
    try:
        result = proc.wait(timeout)
    except (subprocess.TimeoutExpired, KeyboardInterrupt):
        terminate(proc)
        raise
    if result:
        raise subprocess.CalledProcessError(result, command)


def setup():
    target = str(VENV / "bin/python")
    if available([sys.executable, "-m", "pip", "--python", sys.executable, "--version"], os.environ):
        run([sys.executable, "-m", "venv", "--without-pip", str(VENV)], ROOT, os.environ, 120)
        pip = [sys.executable, "-m", "pip", "--python", target]
    else:
        run([sys.executable, "-m", "venv", str(VENV)], ROOT, os.environ, 120)
        pip = [target, "-m", "pip"]
    run([*pip, "install", "-r", "app/requirements-dev.txt"], ROOT, os.environ, 300)
    print("[PASS] Installed app dependencies in", VENV)


class Session:
    def __init__(self, name, modules, key=None, timeout=None):
        self.name = name
        self.root = HOME / "sessions" / name
        self.marker = self.root / ".session.json"
        self.env = environment()
        self.exists = self.root.exists()
        if self.root.is_symlink():
            raise ValueError("Refusing a linked session folder")
        if self.exists:
            if self.marker.is_symlink() or not self.marker.is_file():
                raise ValueError("Unrecognized folder. Choose another session name.")
            state = json.loads(self.marker.read_text())
            if (not isinstance(state, dict) or state.get("name") != name
                    or not isinstance(state.get("id"), str) or state["id"] not in modules):
                raise ValueError("Invalid session marker")
            if key and key != state["id"]:
                raise ValueError(f"Session {name} belongs to {state['id']}. Use --session NAME.")
            key = state["id"]
            self.token = state.get("token")
            if not isinstance(self.token, str) or not re.fullmatch("[0-9a-f]{32}", self.token):
                raise ValueError("Invalid session token")
            self.ports = state.get("ports")
            if not isinstance(self.ports, list) or len(self.ports) != len(modules[key]["ports"]) or not all(
                type(p) is int and 1024 <= p <= 65535 for p in self.ports
            ):
                raise ValueError("Invalid saved ports")
        else:
            self.token = uuid.uuid4().hex
            self.ports = []
        if not key:
            return
        self.key = key
        self.meta = modules[key]
        self.timeout = min(timeout or 900, self.meta["timeout_seconds"])
        self.project = "learn-devops-" + self.token
        self.directory = self.root / "modules" / self.meta["folder"].name
        if self.directory.parent.is_symlink() or self.directory.is_symlink():
            raise ValueError("Refusing a linked module folder")
        self.env["LAB_IMAGE"] = "learn-devops-api:" + self.project
        if self.ports:
            self.env["PROXY_PORT"] = str(self.ports[-1])

    def execute(self, *args, env=None, **kwargs):
        run(list(args), self.directory, env or self.env, self.timeout, self.meta, **kwargs)

    def compose(self, *args, recovery=False):
        # Recover even when the learner has broken the editable Compose file.
        if recovery:
            cmd = ["docker", "compose", "-p", self.project, "-f", ".cleanup.json", *args]
            run(cmd, self.root, self.env, 60)
        else:
            cmd = ["docker", "compose", "-p", self.project, "-f", "lab/docker-compose.yml",
                   "-f", "limits.json", *args]
            run(cmd, self.directory, self.env, self.timeout)

    def snapshot(self):
        self.marker.write_text(json.dumps(dict(name=self.name, id=self.key, token=self.token,
                                               ports=self.ports)))
        for item in ("app/persistent.py", "scripts/beginner.py", "scripts/stack_lab.py", "scripts/platform_lab.py", "scripts/delivery.py",
                     "scripts/cluster.py", "app/main.py", "app/__init__.py", "app/requirements.txt",
                     ".dockerignore", "scripts/verify_tasks.py"):
            target = self.root / item
            target.parent.mkdir(exist_ok=True)
            shutil.copyfile(ROOT / item, target)
        if self.key in ("M28", "M29", "M30", "M31"):
            shutil.copytree(ROOT / "scripts/recovery", self.root / "scripts/recovery",
                            ignore=shutil.ignore_patterns("__pycache__", ".env*", "*.pyc"))
        if self.key in ("M24", "M25", "M26", "M27"):
            shutil.copytree(ROOT / "scripts/observability", self.root / "scripts/observability",
                            ignore=shutil.ignore_patterns("__pycache__", ".env*", "*.pyc"))
        source = self.meta["folder"]
        shutil.copytree(source / "lab", self.directory / "lab",
                        ignore=shutil.ignore_patterns("__pycache__", ".env*", ".venv", ".git"))
        for item in ("README.md", "slides.html", "troubleshooting.md", "verify.sh", "cleanup.sh"):
            shutil.copyfile(source / item, self.directory / item)
        if self.key == "04":
            services = {"api": {"image": self.env["LAB_IMAGE"]}, "proxy": {"image": "nginx:1.30-alpine"}}
            (self.root / ".cleanup.json").write_text(json.dumps({"services": services}))
            caps = dict(cpus=1.0, mem_limit=f"{self.meta['memory_mib']}m", pids_limit=128)
            (self.directory / "limits.json").write_text(json.dumps({"services": {"api": caps, "proxy": caps}}))

    def start_proxy(self):
        self.env["APP_PORT"] = str(self.ports[0])
        log = self.root / "proxy.log"
        with log.open("w") as output, (self.root / ".lease").open("w") as lease:
            fcntl.flock(lease, fcntl.LOCK_EX)
            proc = subprocess.Popen(["bash", "verify.sh", "--serve"], cwd=self.directory,
                                    env=self.env, stdin=subprocess.DEVNULL, stdout=output,
                                    stderr=subprocess.STDOUT, start_new_session=True,
                                    pass_fds=(lease.fileno(),), preexec_fn=lambda: limits(self.meta))
        try:
            end = time.monotonic() + self.timeout
            while not (self.directory / ".ready").exists():
                if proc.poll() is not None:
                    raise ValueError(log.read_text()[-1200:])
                if time.monotonic() >= end:
                    raise TimeoutError("Proxy startup timed out")
                time.sleep(0.1)
        except BaseException:
            if proc.poll() is None:
                terminate(proc)
            raise

    def start(self):
        # Serialize allocation until the new service has bound its ports.
        with (HOME / "ports.lock").open("a") as lock:
            if self.meta["ports"]:
                try:
                    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
                except BlockingIOError:
                    raise ValueError("Another lab is starting. Retry after it binds its ports.") from None
            self._start()

    def _start(self):
        if self.exists:
            raise ValueError("Session already exists. Use lab status, lab reset or another --session.")
        missing = prerequisites(self.meta, self.env)
        if missing:
            raise ValueError("Missing " + ", ".join(missing) + ". Run ./devops doctor.")
        self.ports = allocate(self.meta["ports"])
        if self.ports:
            self.env["PROXY_PORT"] = str(self.ports[-1])
        self.root.mkdir(mode=0o700)
        try:
            self.snapshot()
        except BaseException:
            shutil.rmtree(self.root)
            raise
        self.exists = True
        try:
            if self.key.startswith("M"):
                print(self.meta["challenge"])
                for i, option in enumerate(self.meta["options"], 1):
                    print(i, option)
                print("Verify with --choice 1, 2 or 3")
            elif self.key == "01":
                self.execute("bash", "lab/analyze_logs.sh")
                self.execute("bash", "lab/backup_app.sh")
            elif self.key == "02":
                self.execute("bash", "lab/git_practice.sh")
            elif self.key == "03":
                self.start_proxy()
            else:
                from scripts.pilot import image
                cached = image()
                if available(["docker", "image", "inspect", cached], self.env):
                    # Keep a session-specific tag so shutdown never removes the prepared image.
                    run(["docker", "tag", cached, self.env["LAB_IMAGE"]], self.directory, self.env, 15)
                    flags = ["--no-build", "--pull", "never"]
                else:
                    flags = ["--build"]
                self.compose("up", "-d", *flags, "--wait", "--wait-timeout", "90")
            self.status()
        except BaseException:
            self.stop()
            raise

    def status(self):
        print(f"Session {self.name} | Module {self.key} | {self.directory}")
        if self.ports:
            print(f"Proxy http://127.0.0.1:{self.ports[-1]}/health")
        if self.key == "03":
            print(f"App http://127.0.0.1:{self.ports[0]}/health")
            if not (self.directory / ".ready").exists():
                raise ValueError("Proxy stopped. Use lab reset.")
        if self.key == "04":
            print("Docker project", self.project)
            port = subprocess.check_output(
                ["docker", "compose", "-p", self.project, "-f", ".cleanup.json",
                 "port", "proxy", "8080"], cwd=self.root, env=self.env, timeout=8, text=True)
            if port.strip() != f"127.0.0.1:{self.ports[-1]}":
                raise ValueError("Proxy port changed. Use lab reset.")

    def verify(self, choice=None):
        self.status()
        sys.stdout.flush()
        if self.key.startswith("M"):
            if not choice:
                raise ValueError("Choose a repair with --choice 1, 2 or 3.")
            if "docker" in self.meta["tools"]:
                from scripts.pilot import image
                self.env.update(BASE_IMAGE=image(), PROJECT=self.project)
            self.execute("bash", "verify.sh", choice)
        elif self.key == "04":
            try:
                self.execute("bash", "verify.sh", "--existing", self.project)
            except subprocess.CalledProcessError:
                self.compose("logs", "--tail", "30", "--no-color", recovery=True)
                raise
        elif self.key == "03":
            self.execute("curl", "--noproxy", "*", "-fsS", "--max-time", "5",
                         f"http://127.0.0.1:{self.ports[-1]}/health", stdout=subprocess.DEVNULL)
            app, proxy = allocate([0, 0])
            self.execute("bash", "verify.sh", env=dict(self.env, APP_PORT=str(app), PROXY_PORT=str(proxy)))
        elif self.key == "02":
            self.execute("bash", "verify.sh", "--existing")
        else:
            self.execute("bash", "verify.sh")
        print(f"[PASS] Verified {self.key} in {self.name}")

    def stop(self):
        if not self.exists:
            print("Nothing to clean up.")
            return
        if self.key == "03":
            if self.directory.is_dir():
                (self.directory / ".stop").touch()
            end = time.monotonic() + 12
            with (self.root / ".lease").open("a") as lease:
                while True:
                    try:
                        fcntl.flock(lease, fcntl.LOCK_EX | fcntl.LOCK_NB)
                        break
                    except BlockingIOError:
                        if time.monotonic() >= end:
                            raise TimeoutError("Proxy still stopping. Retry ./devops stop.")
                        time.sleep(0.1)
        elif self.key.startswith("M") and "docker" in self.meta["tools"]:
            self.execute("bash", "cleanup.sh", env=dict(self.env, PROJECT=self.project))
        elif self.key == "04":
            self.compose("down", "--timeout", "5", recovery=True)
            image = self.env["LAB_IMAGE"]
            if available(["docker", "image", "inspect", image], self.env):
                run(["docker", "image", "rm", image], self.directory, self.env, 30)
        shutil.rmtree(self.root)
        self.exists = False
        print(f"[PASS] Removed session {self.name}")


def arguments():
    options = argparse.ArgumentParser(add_help=False, argument_default=argparse.SUPPRESS)
    options.add_argument("--session", help="name of an isolated workspace")
    options.add_argument("--timeout", type=int, help="lower the command timeout in seconds")
    parser = argparse.ArgumentParser(description=__doc__, parents=[options])
    commands = parser.add_subparsers(dest="command", required=True)
    for action in ("doctor", "modules", "setup", "stop"):
        commands.add_parser(action, parents=[options] if action == "stop" else [])
    commands.add_parser("prepare-recovery", help="cache the local security and database tools")
    from scripts import incidents
    incidents.arguments(commands)
    capstone = commands.add_parser("capstone")
    capstone.add_argument("project", choices=["M15", "M19", "M23", "M31", "M35", "all"])
    exam = commands.add_parser("exam")
    exam.add_argument("action", choices=["start", "progress"])
    exam.add_argument("module", nargs="?")
    commands.add_parser("recovery-drill", help="run M28 through M31 and save inventory and recovery reports")
    commands.add_parser("prepare-observability", help="cache the monitoring stack and task instrumentation")
    commands.add_parser("observe", help="rehearse a local incident and inspect it in Grafana")
    commands.add_parser("prepare-cluster", help="cache Kind, kubectl and GitOps images")
    commands.add_parser("prepare-delivery", help="cache delivery, OpenTofu and Ansible images")
    commands.add_parser("prepare-offline", help="cache images for the Docker pilot")
    commands.add_parser("build-dashboard", help="install locked npm dependencies and build the local frontend")
    dashboard = commands.add_parser("start", help="serve the learning dashboard on this computer")
    dashboard.add_argument("--port", type=int, default=8765)
    lab = commands.add_parser("lab")
    actions = lab.add_subparsers(dest="action", required=True)
    for action in ("start", "verify", "reset", "status", "cleanup", "stop"):
        child = actions.add_parser(action, parents=[options])
        if action == "verify":
            child.add_argument("--choice", choices=("1", "2", "3"))
        child.add_argument("id", nargs=None if action == "start" else "?")
    args = parser.parse_args(namespace=argparse.Namespace(session="default", timeout=None))
    if not re.fullmatch("[a-z0-9][a-z0-9-]{0,31}", args.session):
        parser.error("Use 1–32 lowercase letters, digits or hyphens. Start with a letter or digit.")
    if args.timeout is not None and not 1 <= args.timeout <= 900:
        parser.error("Timeout must be between 1 and 900 seconds.")
    return args


def main():
    args = arguments()
    try:
        if args.command == "incident":
            from scripts import incidents
            return incidents.main(args)
        modules = catalog()
        if args.command == "modules":
            for key, meta in modules.items():
                print(f"{key}  {meta['title']}  ({meta['timeout_seconds']}s)")
            return 0
        HOME.mkdir(mode=0o700, parents=True, exist_ok=True)
        if args.command in ("capstone", "exam"):
            from scripts import assessment
            assessment.main(args)
            return 0
        if args.command in ("prepare-recovery", "recovery-drill"):
            from scripts import recovery
            if args.command == "prepare-recovery":
                recovery.prepare()
            else:
                recovery.rehearsal(HOME)
            return 0
        if args.command in ("prepare-observability", "observe"):
            from scripts import observability
            if args.command == "observe":
                observability.observe()
            else:
                observability.prepare()
            return 0
        if args.command == "prepare-cluster":
            from scripts.cluster import prepare
            prepare()
            return 0
        if args.command == "prepare-delivery":
            from scripts.delivery import prepare
            prepare()
            return 0
        if args.command == "prepare-offline":
            from scripts.pilot import prepare
            prepare()
            return 0
        if args.command == "build-dashboard":
            frontend = ROOT / "platform/frontend"
            if not shutil.which("npm"):
                raise ValueError("Install Node.js with npm. See 00-start-here/07-dashboard.md.")
            run(["npm", "ci", "--ignore-scripts", "--no-audit", "--no-fund"], frontend, os.environ, 300)
            run(["npm", "run", "build"], frontend, os.environ, 120)
            print("[PASS] Dashboard built. Run ./devops start.")
            return 0
        if args.command == "start":
            if not 1024 <= args.port <= 65535:
                raise ValueError("Use a port between 1024 and 65535.")
            dist = ROOT / "platform/frontend/dist/index.html"
            if not dist.is_file():
                raise ValueError("Run ./devops build-dashboard first. See 00-start-here/07-dashboard.md.")
            env = environment()
            if not available(["python3", "-c", "import fastapi, uvicorn"], env):
                raise ValueError("Run ./devops setup before starting the dashboard.")
            os.chdir(ROOT)
            os.execvpe("python3", ["python3", "-m", "uvicorn", "scripts.dashboard:app",
                                   "--host", "127.0.0.1", "--port", str(args.port),
                                   "--no-proxy-headers"], env)
        if args.command == "doctor":
            return doctor(modules)
        if args.command == "setup":
            setup()
            return 0
        key = getattr(args, "id", None)
        if key is not None and key not in modules:
            raise ValueError("Unknown module. Use ./devops modules to see available numbers.")
        (HOME / "sessions").mkdir(mode=0o700, exist_ok=True)
        with (HOME / (args.session + ".lock")).open("a") as lock:
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                raise ValueError("Another command is using this session. Retry shortly.") from None
            session = Session(args.session, modules, key, args.timeout)
            action = getattr(args, "action", "stop")
            if action == "start":
                session.start()
            elif action in ("stop", "cleanup"):
                session.stop()
            elif not session.exists:
                raise ValueError("No active session. Try ./devops lab start 01.")
            elif action == "reset":
                key = session.key
                session.stop()
                Session(args.session, modules, key, args.timeout).start()
            elif action == "verify":
                session.verify(args.choice)
            else:
                session.status()
        return 0
    except subprocess.TimeoutExpired as exc:
        print(f"[FAIL] Timed out after {exc.timeout}s. Check resources and retry.", file=sys.stderr)
        return 124
    except KeyboardInterrupt:
        print("[FAIL] Interrupted.", file=sys.stderr)
        return 130
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        print(f"[FAIL] {exc}", file=sys.stderr)
        return 1
