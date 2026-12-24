# Option A: Zero-Install Setup With GitHub Codespaces

**Recommended for your first day.** GitHub Codespaces gives you a real Linux computer inside your browser with Docker, Python, Git, `kubectl`, Kind, Terraform, and linters pre-installed.

> GitHub includes generous free monthly Codespaces hours on personal accounts. Remember to **stop** your codespace when you finish a session (it also auto-stops after inactivity).

## Steps

1. Open [https://github.com/Rohitkr2510/learn_devOps](https://github.com/Rohitkr2510/learn_devOps).
2. Click the green **`<> Code`** button.
3. Switch to the **Codespaces** tab.
4. Click **Create codespace on main**.
5. Wait 1–2 minutes until the editor and bottom terminal appear.

## Verify Your Environment

Run these commands in the bottom terminal:

```bash
python3 --version
git --version
docker --version
```

### Expected Output (versions may be newer)

```text
Python 3.12.x
git version 2.x.x
Docker version 27.x.x
```

If all three print version numbers, you are ready to build!

## When You Finish for the Day

Click **Codespaces** in the bottom-left corner of VS Code → **Stop Current Codespace**. Your files stay saved until you return.
