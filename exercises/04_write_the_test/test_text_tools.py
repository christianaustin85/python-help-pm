"""
Write your tests in this file.

Run them with:
    pytest exercises/04_write_the_test -v

Start by making the two cases from the docstring pass, then work through the
checklist in README.md. One of those cases will NOT pass. That is the point.
"""

from text_tools import truncate


def test_short_text_is_returned_unchanged():
    assert truncate("hello", 10) == "hello"


# Your tests go below. One per behaviour, and name them so that the name alone
# tells you what broke when it fails.
