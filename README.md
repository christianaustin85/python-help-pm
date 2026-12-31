# What is the point?
This repository is designed to give some hands-on practice with some of the "next steps" we discussed.

More specifically, this repository is designed to teach you a few things about:
* Using git in a team-based environment (more than one developer working on a project)
* Using the debugger in VS Code
* Writing and understanding unit tests

Nothing in here is a lecture you read. Each exercise is a small program that is
**already broken**, or a test file that is **already failing**, and your job is
to use a tool to find out why. Reading about breakpoints doesn't teach you
anything; finding a bug you didn't plant does.

Expect to spend 20–40 minutes per exercise. Do them in order — each one assumes
the one before it.

## Setup

You need Python 3.9+ and VS Code with the **Python** extension installed (VS
Code will offer to install it when you open this folder).

```bash
# 1. Make a virtual environment, so this project's packages stay separate
#    from everything else on your machine.
python -m venv .venv

# 2. Activate it.
#    Windows (PowerShell):
.venv\Scripts\Activate.ps1
#    macOS / Linux:
source .venv/bin/activate

# 3. Install pytest (the only dependency).
pip install -r requirements.txt

# 4. Confirm it worked. You should see a pile of failures. That is correct
#    and expected -- those failures are the exercises.
pytest
```

You should get something like `16 failed, 4 passed`. If you get
`command not found` or `no module named pytest`, your virtual environment
isn't activated — look for `(.venv)` at the start of your shell prompt.

> **Tip:** if VS Code doesn't pick up the virtual environment automatically,
> hit `Ctrl+Shift+P`, type "Python: Select Interpreter", and choose the one
> with `.venv` in the path. Half of all "it works in the terminal but not in
> VS Code" problems are this.

## Troubleshooting

### F5 does nothing useful, and the terminal shows `command not found: C:Users...`

You will see something like this, with all the backslashes missing:

```
zsh: command not found: c:Userschrissourcepython-help-pm.venvScriptsactivate
```

**Cause:** your default VS Code terminal is a POSIX shell (WSL, Git Bash, zsh)
but the interpreter is a Windows one. Pressing F5 launches the interpreter
inside the integrated terminal, so a Linux shell is handed a Windows path. It
reads each `\` as an escape character and deletes it, then cannot find the
mangled result. A Linux shell cannot run `python.exe`, so no amount of
selecting interpreters will fix it.

**Fix:** pick *one* operating system and stay in it.

- **All Windows (what this repo is set up for).** `.vscode/settings.json`
  already pins this workspace's terminal to PowerShell, so this should just
  work. If you changed it, put it back:
  ```json
  "terminal.integrated.defaultProfile.windows": "PowerShell"
  ```
  That is workspace-scoped — your normal default terminal elsewhere is
  unaffected.

- **All WSL.** Delete that line, then `Ctrl+Shift+P` → **"WSL: Reopen Folder in
  WSL"**. VS Code restarts as a Linux editor. Now rebuild the venv *from inside
  WSL*, because the Windows one is useless there:
  ```bash
  rm -rf .venv
  python3 -m venv .venv
  source .venv/bin/activate
  pip install -r requirements.txt
  ```
  Then re-select the interpreter (it will be `.venv/bin/python`, no `.exe`).

  Worth knowing: a repo living on `/mnt/c/...` is noticeably slow from WSL and
  file-watching is unreliable. If you go this route, clone it inside the Linux
  filesystem (`~/source/...`) instead.

The thing that does *not* work is a Windows venv with a WSL terminal, or the
reverse. That combination is the error above.

### `Activate.ps1 cannot be loaded because running scripts is disabled`

Windows blocks PowerShell scripts by default. One-time fix, no admin needed:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

`RemoteSigned` blocks scripts *downloaded* from the internet but allows ones
you created locally, which is what a venv's activate script is.

### Breakpoints are hollow grey circles and never hit

The debugger is running different code than you are editing. Usually: you have
two copies of the project open, or you started the program with the ▷ Run
button instead of F5. Run buttons do not attach a debugger — only **F5** and
the bug icon in the Testing panel do.

### Tests don't appear in the Testing panel

`Ctrl+Shift+P` → **"Test: Refresh Tests"**. If they still don't show, open the
Output panel and switch the dropdown to **Python**; the real error is in there,
usually an import failure in a test file.

## The exercises

| # | Folder | What you practise |
| --- | --- | --- |
| 1 | [`01_off_by_one`](exercises/01_off_by_one/) | Setting a breakpoint; reading the Variables panel |
| 2 | [`02_wrong_state`](exercises/02_wrong_state/) | Stepping through a loop; the Watch panel; shared-reference bugs |
| 3 | [`03_exception`](exercises/03_exception/) | Breaking on exceptions; navigating the call stack; conditional breakpoints |
| 4 | [`04_write_the_test`](exercises/04_write_the_test/) | Writing tests from scratch, and finding a real bug by doing it |
| 5 | [`05_red_green`](exercises/05_red_green/) | Making a pre-written failing suite pass; red → green → refactor |
| 6 | [`06_merge_conflict`](exercises/06_merge_conflict/) | Branches, pull requests, and resolving a merge conflict on purpose |

Each folder has its own `README.md` with step-by-step instructions and a
collapsed hint at the bottom.

**Start here:** [`exercises/01_off_by_one/README.md`](exercises/01_off_by_one/README.md)

## The reading, if you want it

Short, and optional — the exercises stand on their own. These are for the
"why," which is the part that doesn't go out of date.

- [**The debugger: what it is and when to reach for it**](docs/01-debugger-basics.md)
  — including why `print()` is a legitimate tool and when to stop using it
- [**Unit tests: what they are actually for**](docs/02-why-tests.md)
  — plus a pytest cheat sheet worth keeping open
- [**Where to go after this repo**](docs/03-resources.md)
  — a short, vetted list of videos, books and courses
- [**Solutions**](docs/solutions.md) — collapsed, one per exercise. Try the
  per-exercise hints first.

## Running the tests

```bash
pytest                              # everything
pytest exercises/01_off_by_one      # one exercise
pytest -v                           # one line per test
pytest --lf                         # only what failed last time
pytest -k "average"                 # only tests matching a name
```

You can also use the **Testing** panel in VS Code — the flask icon in the left
sidebar. It lists every test, runs them on a click, and the little bug icon
next to each one starts the debugger *inside* that test, which is the single
most useful way to investigate a failure.

## A note on how to use this

Two rules that matter more than anything else in here:

1. **Don't read the solutions.** The answers are deliberately dull. The skill
   is in the finding, and you cannot get it by reading about someone else
   finding something.

2. **When a test fails, read the failure message before you touch the code.**
   pytest tells you what it expected and what it got. Beginners reflexively
   jump to the source; the output usually contains the answer, or at least
   narrows it to a line.

If you get stuck for more than fifteen minutes on any one exercise, message me
rather than grinding. Being stuck is normal and asking early is a skill too.
