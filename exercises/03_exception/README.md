# Exercise 3 — Reading the call stack

**Goal: when something blows up deep inside nested function calls, find out
which piece of data caused it.**

## The situation

```
python exercises/03_exception/sales_report.py
```

This crashes. The traceback ends with something like:

```
ValueError: too many values to unpack (expected 4)
```

and points at a line inside `parse_row`. Fine — but there are **six** rows, and
five of them are fine. The traceback does not tell you which row it choked on.
That is the question you actually need answered.

## Do this

1. Open the **Run and Debug** panel (`Ctrl+Shift+D`) and look near the bottom
   for **BREAKPOINTS**. There is a checkbox there called
   **"Uncaught Exceptions"**. Make sure it is ticked.

   This is the single most useful debugger setting most beginners never find.
   It means: *when the program is about to crash, freeze it at the crash site
   instead of exiting.*

2. Press **F5**. The program stops on the failing line, still alive, with all
   of its state intact.

3. Look at the **Call Stack** panel. You will see something like:

   ```
   parse_row          sales_report.py:24
   <listcomp>         sales_report.py:35
   parse_rows         sales_report.py:35
   total_revenue      sales_report.py:40
   <module>           sales_report.py:45
   ```

   Read it bottom-to-top: the module called `total_revenue`, which called
   `parse_rows`, which called `parse_row`, which is where it died. **Each of
   those lines is clickable.**

4. The top frame (`parse_row`) is already selected. Look at the Variables
   panel and find `row`.

   > There it is. That is the bad record, and now you know exactly which one.
   > What is wrong with it compared to the others?

5. Now click the frame *below* it in the Call Stack. The editor jumps to that
   line and the Variables panel changes to show **that function's** local
   variables instead. This is how you answer "ok, but where did this bad value
   come from?" — you walk back up the chain of callers.

6. Fix the data. The row is malformed: a thousands separator snuck into a
   price, splitting one field into two. Correct the line in `RAW_ROWS` so the
   test passes.

7. Now fix the *code* too, so this is less painful next time. Make `parse_row`
   raise a clear error that says which row was bad:

   ```python
   def parse_row(row):
       fields = row.split(",")
       if len(fields) != 4:
           raise ValueError(f"expected 4 fields, got {len(fields)}: {row!r}")
       ...
   ```

   That is the real lesson. A good error message does the debugger's work for
   you before you ever have to open the debugger.

## Bonus: conditional breakpoints

Suppose the file had 50,000 rows instead of six. Stepping through them one at a
time is not happening. Instead:

- **Right-click** in the gutter and choose **"Add Conditional Breakpoint"**.
- Enter: `len(row.split(",")) != 4`

Now the program runs at full speed and only pauses on rows that are actually
broken. This is one of the highest-value tricks in the whole debugger and it
scales to data of any size.

## What you just learned

- "Uncaught Exceptions" turns a crash into a paused program you can inspect.
- The call stack is a *navigable history* of how you got here, not just text.
- Each frame has its own variables, and clicking between frames is how you
  trace a bad value back to its source.
