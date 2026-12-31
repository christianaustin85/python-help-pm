# Where to go after this repo

Curated rather than exhaustive. A giant link dump is the same as no links, so
there are only a few per topic, and I've marked what costs money.

## Debugging

- **[VS Code: Python debugging](https://code.visualstudio.com/docs/python/debugging/)**
  (free) — the canonical reference for every button and every `launch.json`
  option. Bookmark it. It is kept current with the UI, which is exactly why
  this repo doesn't contain screenshots.
- **[Dartmouth's debugging-in-python workshop](https://github.com/dartmouth/debugging-in-python)**
  (free) — a hands-on one-hour workshop on debugging Python in VS Code
  specifically. Closest thing to a guided version of exercises 1–3.
- **[TU Delft, Programming Foundations ch. 10](https://interactivetextbooks.tudelft.nl/programming-foundations-2ed/content/chapter10/debugging.html)**
  (free) — an interactive textbook chapter on breakpoints, stepping and
  inspecting variables, with deliberately buggy practice programs.
- **[GWU: How to Debug Code](https://dats.columbian.gwu.edu/student-resources/technical-resources/how-to-debug-code.html)**
  (free) — short and beginner-aimed, on *when* to reach for a debugger at all.
- **[Real Python: Python Debugging With VS Code](https://realpython.com/lessons/python-debugging-vs-code/)**
  (paid, mostly) — good material, but most of it is behind their subscription.

## Testing

- **[freeCodeCamp: Testing in Python with pytest](https://www.freecodecamp.org/news/testing-in-python-with-pytest/)**
  (free) — roughly a two-hour video course, also on their YouTube channel. If
  you only watch one thing, watch this.
- **[Talk Python: Getting started with pytest](https://talkpython.fm/pytest)**
  (free tier) — Michael Kennedy is a consistently good teacher and the intro
  course is free.
- **[pytest's own docs](https://docs.pytest.org/)** (free) — genuinely good,
  unusually so for a testing library. The "Get Started" and "How-to guides"
  sections are where to look things up.
- **Brian Okken, _Python Testing with pytest_** (Pragmatic Bookshelf, paid) —
  the book to buy once the basics are boring. He also hosts the **Test & Code**
  podcast.
- **[Python Unit Testing (O'Reilly)](https://www.oreilly.com/videos/python-unit-testing/9781807608231/)**
  (paid / library card) — worth checking whether your local library gives free
  O'Reilly access. Many do.

> ⚠️ **A warning about searching for this stuff.** Queries like "best pytest
> course 2026" return a lot of SEO filler: pages that are just lists of YouTube
> titles with generated padding, and "transparent reviews" written by someone
> selling one of the courses they rank. Stick to official docs, universities,
> freeCodeCamp, and named authors with a track record.

## Git in a team

- **[Learn Git Branching](https://learngitbranching.js.org/)** (free) — an
  interactive visual sandbox. The single best way to build a mental model of
  what branching and merging actually do to the commit graph. Do this one.
- **[Pro Git](https://git-scm.com/book/en/v2)** (free, the whole book) — the
  reference. Chapters 2 and 3 cover everything you need for a long time.
- **[Oh Shit, Git!?!](https://ohshitgit.com/)** (free, and
  [dangitgit.com](https://dangitgit.com/) if you prefer it without the
  swearing) — a short list of "I have screwed up in this specific way, how do I
  get out." Keep it open.
- **[GitHub Skills](https://skills.github.com/)** (free) — short guided courses
  that run as real PRs in a real repo. The "Introduction to GitHub" and
  "Reviewing pull requests" ones are directly relevant.

## General "what should I learn next"

- **[Teach Yourself Programming in Ten Years](https://norvig.com/21-days.html)**
  — Peter Norvig, short, and the correct antidote to "learn X in 24 hours."
- **[The Pragmatic Programmer](https://pragprog.com/titles/tpp20/the-pragmatic-programmer-20th-anniversary-edition/)**
  (paid) — the one book I'd push hardest on someone a year into this. It is
  about the craft, not a language.
- **[Python's own tutorial](https://docs.python.org/3/tutorial/)** (free) — many
  people never read it and keep learning Python from random blog posts. Read
  it; it is short and it is correct.

## Things worth learning soon, roughly in order

Once debugging and testing are comfortable:

1. **Virtual environments** (`python -m venv`, or `uv`) — before you install
   your fourth package globally and break something.
2. **A linter and a formatter** — [Ruff](https://docs.astral.sh/ruff/) does
   both, fast, in one tool. It will teach you idioms by correcting you.
3. **Type hints** — `def f(x: int) -> str:`. Optional in Python, but they make
   your editor dramatically more useful and catch a whole class of bug.
4. **Reading a stack trace from a real library**, not just your own code.
5. **CI** — GitHub Actions running your pytest suite on every PR. About fifteen
   lines of YAML, and it turns the test suite from something you remember to
   run into something that cannot be skipped.
6. **`pdb`** — the debugger without a GUI, for when you are on a server over
   SSH. `breakpoint()` in your code drops you into it.

Number 5 is a natural follow-up to this repo and a genuinely satisfying thing
to set up.
