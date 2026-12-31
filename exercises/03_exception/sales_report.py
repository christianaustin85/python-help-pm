"""
Read a few rows of sales data and total them up.

One of the rows is bad. The traceback tells you *what* broke but not
*which row* -- that part is your job.
"""

# In a real program this would come from a CSV file or a database.
RAW_ROWS = [
    "2024-01-05,Widget,12,9.99",
    "2024-01-06,Gadget,3,24.50",
    "2024-01-07,Doohickey,7,14.00",
    "2024-01-08,Widget,5,11.49",
    "2024-01-09,Gizmo,2,1,299.00",
    "2024-01-10,Gadget,1,24.50",
]


def to_number(text):
    """Turn a piece of text from the file into a float."""
    return float(text)


def parse_row(row):
    """Turn one line of text into a dict."""
    date, product, quantity, price = row.split(",")
    return {
        "date": date,
        "product": product,
        "quantity": to_number(quantity),
        "price": to_number(price),
    }


def parse_rows(rows):
    """Turn every line into a dict."""
    return [parse_row(row) for row in rows]


def total_revenue(rows):
    """Add up quantity * price for every row."""
    parsed = parse_rows(rows)
    return sum(row["quantity"] * row["price"] for row in parsed)


if __name__ == "__main__":
    print("total revenue:", total_revenue(RAW_ROWS))
