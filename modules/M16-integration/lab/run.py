from __main__ import check, run, ROOT, LAB, PROJECT

from scripts.delivery import build, isolated

contract = (LAB / "contract.py").read_text()
published = PROJECT + ":stable"


def test(image):
    result = run(*isolated(PROJECT), "--rm", image, "python", "-c", contract, ok=False)
    print(result.stdout, flush=True)
    return result.returncode


broken = build(ROOT, PROJECT, "broken")
check(test(broken) == 42, "The broken candidate must fail the creation contract.")
check(not run("docker", "image", "ls", "-q", published), "Unexpected release before testing.")
print("Blocked the broken candidate", flush=True)
check(choice != 3, "A release tag must wait for the contract test.")
candidate = build(ROOT, PROJECT, "candidate") if choice == 2 else broken
check(test(candidate) == 0, "Check the exact response and read the saved task.")
run("docker", "tag", candidate, published)


def identity(name):
    return run("docker", "image", "inspect", "-f", "{{.Id}}", name)


check(identity(candidate) == identity(published), "Promote the tested artifact.")
artifacts["stable"] = identity(published)
print("Promoted", artifacts["stable"])
