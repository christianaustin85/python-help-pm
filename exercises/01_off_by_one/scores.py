"""
A tiny gradebook helper.

Something in here is wrong. Do not stare at it -- use the debugger.
"""


def average_score(scores):
    """Return the average of a list of test scores."""
    total = 0
    for i in range(1, len(scores)):
        total += scores[i]
    return total / len(scores)


def highest_score(scores):
    """Return the single highest score in the list."""
    best = scores[0]
    for score in scores:
        if score > best:
            best = score
    return best


if __name__ == "__main__":
    # Running this file directly (F5) is a fine way to poke at it.
    my_scores = [90, 80, 100, 70]
    print("average:", average_score(my_scores))
    print("highest:", highest_score(my_scores))
