"""
Group a flat list of products into buckets by category.

The output of this one *looks* almost right, which is what makes it nasty.
"""

PRODUCTS = [
    {"name": "hammer", "category": "tools"},
    {"name": "apple", "category": "food"},
    {"name": "wrench", "category": "tools"},
    {"name": "bread", "category": "food"},
    {"name": "notebook", "category": "office"},
]


def group_by_category(products):
    """Return a dict like {"tools": ["hammer", "wrench"], ...}."""
    all_categories = {product["category"] for product in products}
    grouped = dict.fromkeys(all_categories, [])

    for product in products:
        category = product["category"]
        grouped[category].append(product["name"])

    return grouped


if __name__ == "__main__":
    from pprint import pprint
    pprint(group_by_category(PRODUCTS))
