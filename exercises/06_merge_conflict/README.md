# Exercise 6 — Branches, and surviving a merge conflict

**Goal: cause a merge conflict on purpose, in a safe place, so that the first
one you ever see is not in real work at 11pm.**

Parts 2–4 happen entirely on your own machine, on throwaway branches. You
cannot break anything, and you do not need a second person.

> **Read [docs/04-github-workflow.md](../../docs/04-github-workflow.md) first
> if you haven't.** That covers the collaborative loop — issues, pull requests,
> responding to review. This exercise covers the raw git mechanics underneath
> it, and specifically the one thing that scares people: conflicts.

## Part 1 — The normal flow

This is the loop you will repeat for the rest of your life as a developer.

```bash
# 1. Start from an up-to-date main
git switch main
git pull

# 2. Make a branch for the thing you are about to do.
#    Name it after the work, not after yourself.
git switch -c add-tea-to-list

# 3. Do the work. Add "tea" to shopping_list.txt in your editor, then:
git add exercises/06_merge_conflict/shopping_list.txt
git commit -m "Add tea to the shopping list"

# 4. Push the branch
git push -u origin add-tea-to-list
```

Now go to the repo on GitHub. It will offer a **"Compare & pull request"**
button. Click it, write a sentence about what you changed, and open the PR.

Then look at the **"Files changed"** tab. That green/red diff is what your
teammates actually review. Get in the habit of reading your own diff *before*
anyone else does — you will catch debug prints, commented-out code and stray
`TODO`s nearly every time.

Then **stop and wait for review.** Do not merge it yourself. Someone will read
it and either approve it or ask for changes, and learning to sit with that is
part of the exercise. If changes are requested, you fix them with another
commit on the *same* branch and push again — the PR updates itself. You do not
open a new one.

## Part 2 — Make a conflict happen

A conflict happens when two branches change **the same lines** of the same
file, and git cannot tell which version you meant. It is not an error and it
does not mean anyone did anything wrong.

We will do this entirely on throwaway branches. **Nothing here touches `main`**
— on a real project you never merge into `main` locally anyway, because changes
get there through reviewed pull requests. See
[docs/04-github-workflow.md](../../docs/04-github-workflow.md).

```bash
# Start from an up-to-date main, but immediately get off it.
git switch main
git pull

# This stands in for "main" for the rest of the exercise.
git switch -c conflict-practice
git push -u origin conflict-practice

# Branch A: change the coffee line to "decaf coffee"
git switch -c use-decaf
# ...edit shopping_list.txt: coffee -> decaf coffee...
git commit -am "Switch to decaf"

# Back to the practice branch, and make a DIFFERENT change to that SAME line
git switch conflict-practice
git switch -c use-espresso
# ...edit shopping_list.txt: coffee -> espresso beans...
git commit -am "Switch to espresso"

# Merge the first branch in
git switch conflict-practice
git merge use-decaf          # this works fine

# Now merge the second one
git merge use-espresso       # CONFLICT
```

git stops and tells you:

```
Auto-merging exercises/06_merge_conflict/shopping_list.txt
CONFLICT (content): Merge conflict in exercises/06_merge_conflict/shopping_list.txt
Automatic merge failed; fix conflicts and then commit the result.
```

## Part 3 — Resolve it

Open the file. You will see this, which looks alarming and is not:

```
<<<<<<< HEAD
decaf coffee
=======
espresso beans
>>>>>>> use-espresso
```

Read it as: *"between `<<<<<<<` and `=======` is what main has now. Between
`=======` and `>>>>>>>` is what the incoming branch wants."*

VS Code puts clickable buttons directly above that block: **Accept Current
Change**, **Accept Incoming Change**, **Accept Both Changes**, **Compare
Changes**. Use them, or just edit the text by hand — all they do is delete
the markers and leave the version you picked.

You are also allowed to write something that is neither option. Resolving a
conflict means deciding what the file *should* say, not picking a side.

Then:

```bash
git add exercises/06_merge_conflict/shopping_list.txt
git commit                   # git has already written the message for you
```

Done. That is the whole thing.

When you are finished experimenting, throw the practice branches away — they
have served their purpose and `main` never needs them:

```bash
git switch main
git branch -D conflict-practice use-decaf use-espresso
git push origin --delete conflict-practice
```

(`-D` instead of `-d` means "delete even though it was never merged into
main," which is exactly the situation here.)

## Part 4 — Get out of trouble

The most valuable command in this entire exercise:

```bash
git merge --abort
```

That undoes the merge completely and puts you back where you were, with the
conflict markers removed. If you ever find yourself in a conflict you do not
understand, abort, take a breath, and try again. Nothing is lost.

Related escape hatches worth knowing now:

| Command | What it does |
| --- | --- |
| `git status` | **Run this constantly.** It tells you where you are and what to do next. |
| `git diff` | What have I changed but not staged? |
| `git diff --staged` | What have I staged but not committed? |
| `git log --oneline --graph --all` | Draw the branch structure as a picture |
| `git merge --abort` | Cancel a conflicted merge |
| `git restore <file>` | Throw away uncommitted changes to one file |
| `git switch -` | Go back to the branch I was just on |

## Habits that prevent conflicts

Conflicts are normal, but you can have far fewer of them:

- **Small branches, merged quickly.** A branch that lives for three weeks will
  conflict with everything. A branch that lives for a day usually conflicts
  with nothing.
- **`git pull` before you start work**, every time.
- **One concern per commit.** "Add tea" and "reformat the whole file" should
  not be the same commit, because a reviewer cannot see the real change
  underneath the noise.
- **Never commit generated files** — `__pycache__`, build output, `.venv`.
  They conflict constantly and are worthless in history. That is what the
  `.gitignore` in this repo is for.

## What a commit message is for

The message explains **why**, because the diff already shows **what**.

```
bad:   "fix"
bad:   "changes"
bad:   "update shopping_list.txt"      <- git already knows this
good:  "Switch to decaf; the office machine broke"
```

Six months from now the only reason you will ever read a commit message is to
find out why someone did something strange. Write for that person. It is you.
