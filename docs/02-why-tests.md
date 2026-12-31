# Unit tests: what they are actually for

## The misconception to get rid of first

Tests are not primarily about *proving your code is correct*. You cannot prove
that, and chasing it leads people to write hundreds of pointless tests.

Tests are about **being able to change code without fear**.

Think about the last time you had something working and were afraid to touch
it. That fear is the thing tests remove. A codebase with a good test suite is
one you can rip apart and rebuild, because the suite tells you within seconds
whether you broke something. A codebase without one calcifies: people stop
improving it because the risk is invisible and unbounded.

The secondary benefits are real too, and show up faster:

- **They force you to think about edge cases.** Exercise 4 is this. You find
  the bug by listing situations, not by reading code.
- **They document what the code is supposed to do**, in a form that cannot go
  out of date, because a stale test fails.
- **They make failures specific.** "Something's broken" becomes
  "`test_handles_empty_list` is red," which is a much smaller problem.

## Anatomy of a test

Every test is three steps, often called arrange / act / assert:

```python
def test_average_of_four_scores():
    scores = [90, 80, 100, 70]        # arrange: set up the inputs
    result = average_score(scores)    # act:     do the one thing
    assert result == 85.0             # assert:  state what must be true
```

That's the whole framework. `assert` is plain Python — pytest just gives you a
good failure message when it fails.

## Rules worth internalising now

**One behaviour per test.** If a test checks five things and fails, you learn
almost nothing. If it checks one thing, the name alone tells you what broke.

**Name the test after the behaviour, not the function.** `test_truncate_2` is
useless. `test_result_is_never_longer_than_the_limit` tells you what the code
promised and what it failed to deliver. You are writing these names for
future-you reading a wall of red output.

**Never trust a test you haven't seen fail.** The most common beginner mistake
is a test that passes for the wrong reason — a typo'd assertion, a function
that was never called, a mocked thing that mocked everything. Break the code
on purpose once and confirm the test goes red.

**Don't compare floats with `==`.**

```python
>>> 0.1 + 0.2 == 0.3
False
>>> 0.1 + 0.2
0.30000000000000004
```

This is not a Python quirk; it is how binary floating point works everywhere.
Use `pytest.approx(0.3)`. Exercise 3 has a real example.

**Test behaviour, not implementation.** A test that asserts "this calls that
helper function twice" breaks the moment you refactor, even though nothing is
actually wrong. A test that asserts "given this input, I get this output"
survives rewrites. The second kind is the point.

**Don't chase 100% coverage.** Coverage tells you which lines ran, not whether
they were checked. It is useful for finding whole files nobody tested, and
actively misleading as a target. Test the logic that could plausibly be wrong.

## What to test when you don't know what to test

A checklist that works for almost any function:

- The ordinary case, the one you had in mind when you wrote it
- Empty input — `[]`, `""`, `{}`, `0`
- One item, when you were thinking about many
- The boundary — exactly at the limit, one below, one above
- `None`, where `None` is plausible
- Wrong type, if the function promises to reject it
- Something hostile — a negative number, a huge value, a weird unicode string

Most real bugs live at the edges. The middle of the range is where you were
already paying attention.

## pytest cheat sheet

```bash
pytest                          # run everything (from the repo root)
pytest exercises/01_off_by_one  # just one folder
pytest -v                       # one line per test
pytest -x                       # stop at the first failure
pytest -k "average"             # only tests whose name contains "average"
pytest --lf                     # only the tests that failed last time
pytest -q                       # quiet
```

`pytest --lf` ("last failed") is the one that will change your life. Fix a bug,
re-run only what was broken, iterate in under a second.

```python
import pytest

# expect an exception
def test_rejects_negative_limit():
    with pytest.raises(ValueError):
        truncate("hello", -1)

# same test, many inputs
@pytest.mark.parametrize("limit", [0, 1, 2, 3, 10])
def test_never_exceeds_the_limit(limit):
    assert len(truncate("the quick brown fox", limit)) <= limit

# floats
def test_total():
    assert total_revenue(rows) == pytest.approx(2971.33)

# shared setup
@pytest.fixture
def sample_products():
    return [{"name": "hammer", "category": "tools"}]

def test_uses_the_fixture(sample_products):
    assert group_by_category(sample_products)["tools"] == ["hammer"]
```

Fixtures are the one genuinely pytest-specific idea here. A fixture is setup
code that tests can request by naming it as a parameter. Don't worry about them
until you notice yourself copy-pasting the same three lines into every test.

## Why pytest and not unittest

`unittest` ships with Python and you will see it in older code, so you should be
able to read it. But it requires classes that inherit from `TestCase` and
methods like `self.assertEqual(a, b)`, where pytest just needs a function and a
plain `assert`. Less ceremony, better failure output. Start with pytest; learn
to read `unittest` when you meet it.
