"""
A helper for shortening text to fit in a fixed-width space.

This code *works*. There are no failing tests here, because there are no
tests here at all. That is your job.
"""

ELLIPSIS = "..."


def truncate(text, max_length):
    """Shorten `text` to at most `max_length` characters.

    If the text is too long, cut it and add "..." on the end, so that the
    result is still no longer than `max_length`.

    >>> truncate("hello", 10)
    'hello'
    >>> truncate("the quick brown fox", 10)
    'the qui...'
    """
    if len(text) <= max_length:
        return text
    return text[:max_length - len(ELLIPSIS)] + ELLIPSIS


if __name__ == "__main__":
    print(truncate("hello", 10))
    print(truncate("the quick brown fox", 10))
