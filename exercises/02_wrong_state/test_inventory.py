from inventory import PRODUCTS, group_by_category


def test_tools_bucket():
    grouped = group_by_category(PRODUCTS)
    assert grouped["tools"] == ["hammer", "wrench"]


def test_office_bucket_has_one_item():
    grouped = group_by_category(PRODUCTS)
    assert grouped["office"] == ["notebook"]


def test_every_category_is_present():
    grouped = group_by_category(PRODUCTS)
    assert sorted(grouped.keys()) == ["food", "office", "tools"]
