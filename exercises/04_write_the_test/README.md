# Exercise 4 — Writing the tests yourself

**Goal: learn that writing tests is mostly the act of asking "what else could
be true?"**

## The situation

`text_tools.py` has one small function, `truncate()`. It appears to work. The
examples in its docstring come out right.

There is no failing test here. There is barely a test file at all.

## Do this

Write tests in `test_text_tools.py`. One test function per behaviour. Work
down this checklist and write a test for each line **before** you check whether
it passes:

- [ ] Text shorter than the limit comes back untouched. *(done for you)*
- [ ] Text longer than the limit gets cut and ends with `...`
- [ ] The result is **never** longer than `max_length`
- [ ] Text that is *exactly* `max_length` characters comes back untouched
- [ ] Text that is one character over the limit
- [ ] An empty string `""`
- [ ] A `max_length` of `5`, with a long input
- [ ] A `max_length` of `3`, with a long input
- [ ] A `max_length` of `2`, with a long input
- [ ] A `max_length` of `0`

The shape of a test is always the same three steps:

```python
def test_result_is_never_longer_than_the_limit():
    result = truncate("the quick brown fox", 10)   # 1. do the thing
    assert len(result) <= 10                       # 2. state what must be true
```

(Step 3 is "the name says what it checks," which you do in the `def` line.)

## The payoff

Somewhere in that checklist is a case where `truncate()` returns something
**longer** than `max_length`, which is the one thing it promised never to do.

You did not find that bug by reading the code. You found it by sitting down
and listing the situations the code might face. That is the entire skill.
Writing tests is not clerical work you do after the real work — it is a
structured way of thinking about what your code actually claims.

When you find it:

1. Don't fix it yet. First make sure your test *fails*, and read the failure
   message. If a test can't fail, it isn't testing anything.
2. Then fix `truncate()`.
3. Then run the test again and watch it pass.

That order — **see it fail, then fix, then see it pass** — matters. A test you
have never seen fail is a test you cannot trust.

## Useful pytest bits

```python
import pytest

# Check that something raises
def test_negative_limit_is_rejected():
    with pytest.raises(ValueError):
        truncate("hello", -1)

# Run the same test over many inputs
@pytest.mark.parametrize("limit", [0, 1, 2, 3, 4, 5, 10])
def test_never_exceeds_the_limit(limit):
    assert len(truncate("the quick brown fox", limit)) <= limit
```

That `parametrize` decorator is how you'd cover the whole bottom half of the
checklist in four lines. Try rewriting your tests with it once they pass.

## Nudge, if you are stuck

<details>
<summary>Click for a hint</summary>

`ELLIPSIS` is three characters long. So when `max_length` is `2`, the slice
becomes `text[:2 - 3]`, which is `text[:-1]`. A negative slice index does not
mean "nothing" — it means "count from the end," so you get almost the entire
string back, and then `...` is glued onto it.

`truncate("the quick brown fox", 2)` returns a 21-character string when you
asked for 2.
</details>
