import pytest

from sales_report import RAW_ROWS, parse_row, total_revenue


def test_parses_a_good_row():
    assert parse_row("2024-01-05,Widget,12,9.99") == {
        "date": "2024-01-05",
        "product": "Widget",
        "quantity": 12.0,
        "price": 9.99,
    }


def test_total_revenue_of_the_whole_file():
    # 12*9.99 + 3*24.50 + 7*14.00 + 5*11.49 + 2*1299.00 + 1*24.50
    #
    # Note the pytest.approx(). Never compare floats with plain == in a test.
    # 0.1 + 0.2 == 0.3 is False in Python (and in every other language that
    # uses the same number format). The moment money or averages are involved,
    # reach for approx. See ../../docs/02-why-tests.md.
    assert total_revenue(RAW_ROWS) == pytest.approx(2971.33)
