# Solutions

Stop. Go back and try it with the debugger first — the finding is the whole
exercise, and reading the answer costs you the thing you came for.

If you are properly stuck, each exercise README has a **"Nudge, if you are
stuck"** section at the bottom with a hint that points at the problem without
giving it away. Try that before this file.

Still here? Fine. Each answer is collapsed, so you can open one without
spoiling the others.

---

## Exercise 1 — off by one

<details>
<summary>Show the answer</summary>

`average_score` starts its loop at index `1`, which silently skips the first
score:

```python
for i in range(1, len(scores)):     # <- starts at 1
```

Fix:

```python
def average_score(scores):
    total = 0
    for i in range(len(scores)):    # range(n) starts at 0
        total += scores[i]
    return total / len(scores)
```

More idiomatically, you don't need the index at all:

```python
def average_score(scores):
    return sum(scores) / len(scores)
```

Both pass. The second is what you'd write in real code — if you don't use `i`
for anything except `scores[i]`, loop over the list directly.

**What the debugger showed you:** `i` was `1` on the first iteration instead
of `0`, visible immediately in the Variables panel.

Note that `highest_score` was fine all along. Part of the exercise is that two
tests failed and one passed, so the failures told you *where* to look.
</details>

---

## Exercise 2 — shared mutable state

<details>
<summary>Show the answer</summary>

```python
grouped = dict.fromkeys(all_categories, [])
```

`dict.fromkeys` evaluates that `[]` **once** and points every key at the same
list object. Appending via any key appends to all of them.

Fix — a dict comprehension, which creates a fresh list per key:

```python
grouped = {category: [] for category in all_categories}
```

Or skip the pre-population entirely, which is what most people reach for:

```python
from collections import defaultdict

def group_by_category(products):
    grouped = defaultdict(list)
    for product in products:
        grouped[product["category"]].append(product["name"])
    return dict(grouped)
```

`defaultdict(list)` means "if a key is missing, create a new empty list for
it." This is the idiomatic Python answer and worth adding to your vocabulary.

**What the debugger showed you:** a single `append` made three keys change at
once, which is only possible if they are the same object. `grouped["tools"] is
grouped["food"]` → `True`.
</details>

---

## Exercise 3 — reading the call stack

<details>
<summary>Show the answer</summary>

The bad row is:

```python
"2024-01-09,Gizmo,2,1,299.00",
```

A thousands separator in the price splits that field into two, so the row has
five fields instead of four and the unpacking in `parse_row` fails.

Fix the data:

```python
"2024-01-09,Gizmo,2,1299.00",
```

Then make the error message useful, which is the actual lesson:

```python
def parse_row(row):
    fields = row.split(",")
    if len(fields) != 4:
        raise ValueError(f"expected 4 fields, got {len(fields)}: {row!r}")
    date, product, quantity, price = fields
    ...
```

Now the crash tells you which row broke without opening a debugger at all. The
`!r` in the f-string gives you `repr()`, which shows quotes and escapes — use
it in error messages so a trailing space or `'\n'` is visible.

**What the debugger showed you:** "Uncaught Exceptions" froze the program at
the crash, and `row` in the Variables panel named the culprit instantly. The
traceback alone told you the function but not the data.
</details>

---

## Exercise 4 — writing the tests

<details>
<summary>Show the answer</summary>

The bug fires when `max_length` is less than `len(ELLIPSIS)`, i.e. 0, 1 or 2:

```python
return text[:max_length - len(ELLIPSIS)] + ELLIPSIS
```

With `max_length=2`, the slice is `text[:-1]` — a *negative* index, which means
"all but the last character" rather than "nothing". So:

```python
>>> truncate("the quick brown fox", 2)
'the quick brown fo...'      # 21 characters, when 2 were requested
```

One fix:

```python
def truncate(text, max_length):
    if max_length < 0:
        raise ValueError("max_length cannot be negative")
    if len(text) <= max_length:
        return text
    if max_length <= len(ELLIPSIS):
        return ELLIPSIS[:max_length]
    return text[:max_length - len(ELLIPSIS)] + ELLIPSIS
```

There is a judgement call here with no single right answer: when there isn't
room for both text and an ellipsis, should you return `".."`, or `"th"`, or
raise? Any is defensible. What matters is that you *decided*, and that a test
now records the decision. That is a thing tests do that people underrate —
they pin down the answers to questions the original author never asked.

A test that catches it:

```python
@pytest.mark.parametrize("limit", [0, 1, 2, 3, 4, 5, 10, 19, 20])
def test_result_never_exceeds_the_limit(limit):
    assert len(truncate("the quick brown fox", limit)) <= limit
```

**The point:** no debugger needed. You found this by enumerating cases.
</details>

---

## Exercise 5 — red, green, refactor

<details>
<summary>Show the answer</summary>

```python
def initials(name):
    return "".join(part[0].upper() + "." for part in name.split())
```

Walking through it:

- `name.split()` with no arguments handles every whitespace case at once —
  leading, trailing and repeated spaces are ignored, and `"".split()` is `[]`,
  which makes the two empty-string tests pass for free.
- `part[0]` is the first character; `.upper()` handles lowercase input.
- The hyphenated-surname test passes without any special handling, because
  `"Johnson-Goble"` contains no whitespace and is therefore one part.

A more beginner-shaped version that passes identically:

```python
def initials(name):
    result = ""
    for part in name.split():
        result += part[0].upper() + "."
    return result
```

Write that one first if the comprehension doesn't come naturally. Get it green,
*then* compress it — and re-run the tests to prove the compression was safe.
That is the "refactor" step, and the fact that you can do it fearlessly is the
entire argument for having tests.
</details>
