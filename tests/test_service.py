import pytest

from inventory import reserve_stock


@pytest.mark.parametrize(("units", "expected"), [(0, 0), (12, 12), (24, 24), (25, 36)])
def test_split_shipment(units, expected):
    result = reserve_stock(units, 12)
    assert result["reserved_units"] == expected


@pytest.mark.parametrize(("units", "capacity"), [(-1, 12), (3, 0)])
def test_invalid_dimensions(units, capacity):
    with pytest.raises(ValueError):
        reserve_stock(units, capacity)
