# Working on this the way a team works

Exercise 6 teaches you the git *commands*. This document is the **loop** those
commands live inside — the one you will repeat every working day for the rest
of your career. It is worth more than any single command.

You have probably been doing this so far:

```
edit files -> git add . -> git commit -m "stuff" -> git push
```

...straight onto `main`, alone. That works fine alone, and it stops working the
moment a second person is involved. Here is what replaces it.

## The loop, in one picture

```
pick an issue
     |
     v
branch off an up-to-date main
     |
     v
small commits as you work  <--------+
     |                              |
     v                              |
push + open a pull request          | review comes back
     |                              | asking for changes
     v                              |
code review  -----------------------+
     |
     | approved
     v
merge, delete the branch
     |
     v
back to main, pull, repeat
```

Nothing ever goes directly onto `main`. Everything arrives through a pull
request that someone looked at.

## One time only: get set up

```bash
git clone git@github.com:christianaustin85/python-help-pm.git
cd python-help-pm
```

Tell git who you are, if you have not already:

```bash
git config --global user.name "Your Name"
git config --global user.email "your@email.com"
```

Then follow the setup in the main [README](../README.md).

## For every piece of work

### 1. Start from a fresh `main`

```bash
git switch main
git pull
```

Do this **every single time**, even if you pulled an hour ago. Branching off a
stale `main` is the single most common cause of merge conflicts, and it is
completely avoidable.

### 2. Make a branch

```bash
git switch -c fix-average-score
```

Name it after **the work**, not after yourself. `fix-average-score` tells a
reviewer what the branch is for. `chris-branch-2` tells them nothing. Common
conventions you will see at work:

```
fix/average-score-skips-first-element
feat/add-initials-function
docs/clarify-setup-steps
```

Any of these is fine. Consistency matters more than which one.

### 3. Commit as you go

```bash
git add exercises/01_off_by_one/scores.py
git commit -m "Start the loop at index 0 so the first score is counted"
```

Commit **small and often**. A commit should be one coherent change you could
describe in a sentence. Resist the urge to do all the work and then make one
giant commit at the end — if you later discover you broke something, small
commits let you find exactly where.

Note `git add <specific file>` rather than `git add .`. Get in the habit of
knowing what you are committing. `git add .` is how debug prints and stray
files end up in history.

Use `git status` and `git diff` constantly. There is no such thing as checking
too often.

### 4. Push the branch

```bash
git push -u origin fix-average-score
```

The `-u` only matters the first time; it links your local branch to the remote
one, so afterwards plain `git push` works.

### 5. Open the pull request

Go to the repo on GitHub. It will show a banner offering **"Compare & pull
request"**. Or from the terminal:

```bash
gh pr create --fill --web
```

Write a description that answers three things:

```markdown
## What
Starts the loop in `average_score` at index 0 instead of 1.

## Why
The old loop skipped `scores[0]` entirely, so every average was too low.
Found it by setting a breakpoint on the accumulator line and seeing `i` come
in as 1 on the first iteration.

## How I know it works
`pytest exercises/01_off_by_one` -- 3 passed.

Closes #1
```

That `Closes #1` is not decoration. GitHub links the PR to issue #1 and
**automatically closes the issue when the PR merges.** Also accepted: `Fixes`,
`Resolves`.

### 6. Read your own diff first

Before you ask anyone to look at it, open the **"Files changed"** tab and read
it yourself. Every time. You will catch a leftover `print()`, a commented-out
experiment, or a file you did not mean to touch in maybe a third of your own
PRs. Reviewing yourself first is a courtesy, and it is also how you stop being
embarrassed.

### 7. Respond to review

**This is the part nobody explains, and it is the part that confuses everyone.**

When a reviewer asks for a change, you do **not** open a new PR. You do not
start over. You just commit on the same branch and push again:

```bash
# make the requested change
git add exercises/01_off_by_one/scores.py
git commit -m "Use sum() instead of a manual loop, per review"
git push
```

The pull request **updates itself**. Same PR, same discussion, now with your
new commits in it. That is the whole mechanism.

While you are in there:

- Reply to each comment, even if only "done" or "good catch."
- If you disagree with a comment, **say so.** Review is a conversation, not
  orders. "I thought about that but kept the explicit loop because the
  exercise is about reading index variables — happy to change it" is a
  completely normal and welcome reply. Reviewers are often wrong, and a
  reviewer who never gets pushback stops thinking carefully.
- Use **"Resolve conversation"** on threads that are genuinely handled.

### 8. Merge, and clean up

Once it is approved, hit **"Squash and merge"**.

> **Squash** collapses all the commits on your branch into one commit on
> `main`. So `main` gets a single tidy entry per change, while your branch's
> messy "fix typo", "oops", "actually fix typo" history disappears. This is
> what most teams use. The alternative, "Create a merge commit", keeps every
> commit and is better when the individual commits are each meaningful.

Then delete the branch (GitHub offers a button) and go home:

```bash
git switch main
git pull
git branch -d fix-average-score    # delete your local copy too
```

That last step matters. Without it you accumulate dozens of stale local
branches and lose track of what is real.

## When `main` has moved on without you

You will open PR #2 while PR #1 is still waiting. Then #1 merges, and GitHub
tells you your branch is **"out of date with the base branch."**

This is normal and not a problem. Either click **"Update branch"** on the PR
page, or from the terminal:

```bash
git switch main
git pull
git switch fix-group-by-category
git merge main           # bring main's new commits into your branch
```

If that produces a conflict, you already know what to do — see
[exercise 6](../exercises/06_merge_conflict/README.md). Resolve it, commit,
push, and the PR goes green again.

You will also hear about `git rebase main` as an alternative to `git merge
main`. It produces a cleaner history and is slightly more dangerous. **Learn
merge first.** Come back to rebase in a few months, and when you do, learn the
rule "never rebase a branch someone else is working on" at the same time.

## Suggested order for this repo

Do one exercise per branch, one PR per exercise:

| Issue | Branch | Exercise |
| --- | --- | --- |
| #1 | `fix/average-score` | 1 — off by one |
| #2 | `fix/shared-list-bug` | 2 — shared state |
| #3 | `fix/sales-report-errors` | 3 — call stack |
| #4 | `test/truncate-coverage` | 4 — write the tests |
| #5 | `feat/initials-function` | 5 — red/green |
| #6 | `practice/merge-conflict` | 6 — conflicts |

Six PRs. By the last one the loop will feel boring, which is exactly the goal —
it should be muscle memory, not something you think about.

## Why bother with all this ceremony

It is reasonable to look at this and think it is a lot of process for a
one-line fix. Here is what each piece is actually buying:

- **The branch** means `main` always works. You can experiment freely because
  nothing you do can break the thing everyone else depends on.
- **The pull request** creates a record of *why* a change happened, which the
  code itself can never tell you. In two years someone will ask "why is this
  written so strangely?" and the PR is the answer.
- **The review** catches bugs, yes — but mostly it spreads knowledge. It means
  two people understand every part of the system instead of one, which is what
  stops a codebase from having load-bearing people who can never go on holiday.
- **The issue** means work is visible. Nobody has to ask what you are doing,
  and two people never accidentally do the same job.

None of it is bureaucracy for its own sake. Every piece exists because a team
got burned by not having it.

## A short glossary

| Term | What it means |
| --- | --- |
| **origin** | The nickname for the remote repo you cloned from |
| **main** | The branch that is considered the real, working state |
| **upstream** | The original repo, when you are working from a fork |
| **PR / MR** | Pull request (GitHub) / merge request (GitLab). Same thing |
| **LGTM** | "Looks good to me" — an approval |
| **nit** | A trivial comment the reviewer does not want to block on |
| **WIP** | Work in progress; a PR opened early for feedback, not to merge |
| **CI** | Automation that runs your tests on every PR |
| **rubber stamp** | Approving without really reading. Do not do this |
