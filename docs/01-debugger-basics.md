# The debugger: what it is and when to reach for it

This is the short conceptual version. For "which button does what," the
[official VS Code docs](https://code.visualstudio.com/docs/python/debugging/)
are better than anything I could write here, and they stay current with the UI.

## The one idea

Normally your program runs start to finish and you only see what it chose to
print. A debugger lets you **freeze it mid-run and look around** — at every
variable, in every function on the way down.

That is it. Everything else is detail.

## Print debugging is not shameful

You will meet people who imply that `print()` is for amateurs. Ignore them.
Working developers use prints constantly, because for simple questions it is
the fastest path to an answer. If you want to know whether a function got
called at all, `print("here")` beats setting up a debug session.

Prints are the right tool when:

- You want one or two specific values
- The code runs fast and you can read the output
- You already have a strong hypothesis and just need to confirm it

Prints stop being the right tool when:

- You don't know *where* the problem is, so you don't know where to put them
- You'd need to print a dozen things to see the shape of the problem
- The bug is in a loop with 10,000 iterations
- Something throws and you need the state at the moment it threw
- You find yourself adding prints, running, removing prints, adding different
  prints, running again — that cycle is what the debugger replaces

The real rule: **when you are on your third round of adding print statements,
stop and open the debugger.** That is the signal.

## The four things worth learning

In rough order of how often you will use them:

### 1. Breakpoint + Variables panel
Click the gutter, press F5, look at the left panel. Answers "what is in this
variable right now?" — which is most of debugging. *(Exercise 1)*

### 2. Step Over (F10)
Run one line at a time and watch variables change. Answers "where exactly does
this go wrong?" *(Exercise 2)*

### 3. Break on uncaught exceptions + the Call Stack
Freeze the program at a crash instead of letting it exit, then walk back up
through the callers. Answers "which piece of data caused this, and where did
it come from?" *(Exercise 3)*

### 4. Conditional breakpoints
`i == 4999` or `row["id"] is None`. Pause only when something interesting is
true, so you can debug large loops without stepping a thousand times.
*(Exercise 3, bonus section)*

Those four cover the overwhelming majority of real debugging. There is a lot
more in there — watch expressions, logpoints, attaching to a running process,
`breakpoint()` in code, remote debugging — but none of it matters until the
four above are automatic.

## A method, not just a tool

The tool is the easy part. The habit is harder, and it is this:

1. **Reproduce it reliably.** A bug you can't trigger on demand is a bug you
   can't fix. Before anything else, find the exact input that breaks it.
2. **Form one hypothesis.** Not "something's wrong with the parsing" — rather
   "I think `quantity` is a string here instead of a number."
3. **Check it.** Breakpoint, look, confirm or deny. One question at a time.
4. **Narrow.** Each answer should cut the search space roughly in half, like
   guessing a number between 1 and 100. If you're randomly poking at lines,
   go back to step 2.
5. **Fix it, then write a test for it** so it cannot come back silently.

Step 5 is the bridge to the testing half of this repo. A bug you fixed without
a test is a bug that is free to return.

## When you are properly stuck

- **Explain it out loud**, to a person, a rubber duck, or a text box you never
  send. Stating the problem precisely solves a surprising share of bugs,
  because the vagueness in your explanation *is* the gap in your understanding.
- **Check your assumptions, starting with the dumbest one.** Is the file you're
  editing the file that's running? Did you save? Is the function even called?
- **Make it smaller.** Delete everything irrelevant until you have ten lines
  that still misbehave. Usually the bug becomes obvious before you finish.
- **Walk away for fifteen minutes.** Genuinely effective, genuinely annoying.
