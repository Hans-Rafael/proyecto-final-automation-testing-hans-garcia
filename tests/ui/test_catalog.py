import pytest

pytestmark = pytest.mark.ui


@pytest.mark.parametrize("order, getter, descending", [
    ("az", "product_names", False),
    ("za", "product_names", True),
    ("lohi", "product_prices", False),
    ("hilo", "product_prices", True),
])
def test_sort_products(inventory_page, order, getter, descending):
    inventory_page.sort_by(order)
    values = getattr(inventory_page, getter)()
    assert len(values) == 6
    assert values == sorted(values, reverse=descending)
