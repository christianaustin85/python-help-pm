# Exercise 1 — Your first breakpoint

**Goal: stop a running program in the middle and look at it.**

## The situation

`scores.py` has two functions. One of them is wrong. Two of the three tests
in `test_scores.py` fail.

## Do this

1. **Don't read `scores.py` closely yet.** Seriously. The whole point of this
   exercise is to find the bug with a tool instead of with your eyes. You will
   not always be able to spot bugs by reading, so practice the other way now.

2. Run the tests so you can see the failure:

   ```
   pytest exercises/01_off_by_one
   ```

   Read the output. Note *what* it expected and *what* it got. `85.0` vs
   `62.5` is a clue all by itself — the answer is too small.

3. Open `scores.py`. Click in the narrow gutter just to the **left of the line
   number** on the line `total += scores[i]`. A red dot appears. That is a
   **breakpoint**: "pause the program when you reach this line."

4. Press **F5** and pick **"Python: Debug the file I'm looking at"**.

5. The program starts, then freezes, and the line highlights. It has *not* run
   that line yet — it is paused right before it.

6. Look at the **Variables** panel on the left. You should see `i`, `total`,
   and `scores`. **Look at `i`.**

   > This is the moment. What is `i` the very first time through the loop?
   > What *should* it be, if you want to add up every score in the list?

7. Press **F5** again (Continue) to run until the breakpoint is hit again, and
   watch `total` climb. Does it ever include the first score?

8. Fix it. Re-run the tests. One pass becomes three.

## What you just learned

A breakpoint plus the Variables panel answers the question *"what is actually
in this variable right now?"* — which is almost always the question you have
when code misbehaves. You did not have to guess, and you did not have to add
and remove a pile of `print()` calls.

## The buttons at the top

While paused, a little toolbar floats at the top of the window:

| Button | Key | What it does |
| --- | --- | --- |
| Continue | `F5` | Run until the next breakpoint (or the end) |
| Step Over | `F10` | Run this one line, then pause again |
| Step Into | `F11` | If this line calls a function, go *inside* it |
| Step Out | `Shift+F11` | Finish the current function and pause at the caller |
| Restart | `Ctrl+Shift+F5` | Start over from the top |
| Stop | `Shift+F5` | Give up and kill it |

You will use `F10` ("step over") more than all the others combined. It is how
you walk through a function one line at a time and watch the variables change.

## Nudge, if you are stuck

<details>
<summary>Click for a hint</summary>

Python lists are indexed from `0`, not `1`. The first element of
`[90, 80, 100, 70]` is `scores[0]`, which is `90`. Now look again at what `i`
starts at.
</details>
