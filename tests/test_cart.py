from shop.cart import apply_discount, line_total, rank_items, subtotal, total


def test_total_with_tax():
    assert total([(100.0, 1)], region="TW") == 105.0


def test_discount_save10():
    assert apply_discount(200.0, "SAVE10") == 180.0


def test_rank_items_ties_keep_order():
    items = [(5.0, 2), (10.0, 1), (1.0, 3)]
    assert rank_items(items) == [(5.0, 2), (10.0, 1), (1.0, 3)]


def test_line_total_rounding():
    assert line_total(0.29, 3) == 0.87


def test_subtotal():
    assert subtotal([(2.5, 2), (1.25, 4)]) == 10.0


def test_total_us_no_tax():
    assert total([(40.0, 2)], region="US") == 80.0


def test_rates_table_has_regions(rate_table):
    assert {"TW", "JP", "US"} <= set(rate_table)
