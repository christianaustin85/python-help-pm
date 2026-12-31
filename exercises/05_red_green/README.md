# Exercise 5 — Tests first, code second

**Goal: write code to satisfy a specification that already exists as tests.**

## The situation

`test_initials.py` is complete. `initials.py` is empty. Every single test
fails.

This is backwards from how you have probably been writing code, and it is the
point of the exercise.

## Do this

1. Run the tests and watch them all fail:

   ```
   pytest exercises/05_red_green -v
   ```

   `-v` gives you one line per test. Read the test *names*. Eleven cases,
   each describing one thing the function must do. (Nine test functions -- the
   last one is parametrised, so it counts as three.)

2. **Read `test_initials.py` before you write anything.** It is not just a
   checker — it is the most precise description of the function that exists.
   It tells you the name, the argument, the return type, and every edge case
   you have to handle. You never have to guess what "done" means.

3. Write `initials()` in `initials.py`. Make the tests pass **one at a time**.
   Run the suite after each small change. Watch the number of failures drop.

4. Do not try to write the whole thing perfectly in one go. Get
   `test_two_part_name` passing with the dumbest code that could possibly
   work, then make the next one pass, and so on. The suite tells you
   immediately if you broke something you had already fixed — which is the
   thing tests are really for.

## What you just learned

This is "red, green, refactor":

- **Red** — a failing test that describes what you want.
- **Green** — the simplest code that makes it pass. Ugly is fine here.
- **Refactor** — now clean it up, with the tests there to catch you if you
  break it.

The third step is the one people skip, and it is where tests pay for
themselves. Once the suite is green you can rip the function apart and rewrite
it confidently, because you will know within a second if you got it wrong.

Try it: once all eleven pass, rewrite `initials()` as a one-line list
comprehension or a `"".join(...)` and confirm it is still green.

## Why "do not edit the tests"

Because the temptation, when a test fails, is to change the test. Sometimes
that is correct — tests are code and can be wrong. But a beginner who edits
tests to make them pass has built a suite that proves nothing. Get in the habit
of treating a red test as a real question about your code first.

## Nudge, if you are stuck

<details>
<summary>Click for a hint</summary>

`"  Alan   Turing  ".split()` with no arguments handles all the whitespace
cases for you — it ignores leading, trailing, and repeated whitespace, and
`"".split()` returns `[]`. That one call covers three of the cases on its own.
</details>
