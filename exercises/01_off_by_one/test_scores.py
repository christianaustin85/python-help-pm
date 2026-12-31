from scores import average_score, highest_score


def test_average_of_four_scores():
    # 90 + 80 + 100 + 70 = 340, and 340 / 4 = 85.0
    assert average_score([90, 80, 100, 70]) == 85.0


def test_average_of_one_score():
    assert average_score([42]) == 42.0


def test_highest_score():
    assert highest_score([90, 80, 100, 70]) == 100
