# Exercise 2 — Watching a variable change over time

**Goal: step through a loop and catch the exact iteration where things go wrong.**

## The situation

`group_by_category()` is supposed to sort a flat list of products into buckets.
The dictionary it returns has all the right *keys*, so at a glance it looks
fine. The values are wrong in a specific and surprising way.

## Do this

1. Run it and look at the output first:

   ```
   python exercises/02_wrong_state/inventory.py
   ```

   Every bucket contains every product. Why would that happen?

2. Put a breakpoint on the line `grouped[category].append(product["name"])`.

3. Press **F5** → **"Python: Debug the file I'm looking at"**.

4. In the Variables panel, expand `grouped`. Right now it has three keys, each
   with an empty list.

5. Press **F10** (Step Over) **once**. You just appended `"hammer"` to
   `grouped["tools"]`.

   > **Look at `grouped` now. Not just the `tools` key — all three.**
   >
   > You appended to one bucket. How many buckets changed?

6. That is the bug, and you can *see* it happen. You are not inferring it from
   output; you are watching one `append` land in three places at once.

7. Ask yourself why. If three keys change when you touch one of them, then
   those three keys are not pointing at three different lists. They are
   pointing at **the same list object**.

8. Fix `group_by_category` so each category gets its own list. There is more
   than one correct way; `collections.defaultdict` is the idiomatic one, but a
   plain dict comprehension or an `if category not in grouped` check are all
   fine.

## The Watch panel

Stepping and then hunting through Variables gets tedious. Underneath Variables
there is a **Watch** panel. Click `+` and type:

```
grouped
```

Now it is pinned to the top and you can watch just that one thing as you press
`F10` repeatedly. You can put any Python expression in there, not just a
variable name — try `len(grouped["tools"])` too.

## Why this one matters

This is a *shared reference* bug, and it is one of the most common real bugs
in Python. It is also nearly invisible when you read the code, because
`dict.fromkeys(keys, [])` looks like it is saying "give each key an empty
list." It is actually saying "give each key *this one* empty list." The
debugger makes a subtle, abstract mistake into something you can watch happen.

The cousin of this bug is a mutable default argument:

```python
def add_item(item, basket=[]):   # the [] is created ONCE, not per call
    basket.append(item)
    return basket
```

Same cause. Now you will recognize it.

## Nudge, if you are stuck

<details>
<summary>Click for a hint</summary>

Try this in a Python prompt:

```python
>>> shared = dict.fromkeys(["a", "b"], [])
>>> shared["a"].append(1)
>>> shared
{'a': [1], 'b': [1]}
>>> shared["a"] is shared["b"]
True
```

`is` asks "are these literally the same object in memory?" The answer is yes,
and that is the whole problem.
</details>
