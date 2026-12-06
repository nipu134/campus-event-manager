import pytest
from app.pricing import (FullPrice, StaffDiscount, StudentDiscount,
                         get_pricing_strategy)


@pytest.mark.parametrize("strategy,expected", [
    (FullPrice(), 100.0), (StudentDiscount(), 50.0), (StaffDiscount(), 80.0),
])
def test_strategies_compute_price(strategy, expected):
    assert strategy.price(100.0) == expected


@pytest.mark.parametrize("role,cls", [
    ("student", StudentDiscount), ("staff", StaffDiscount), ("guest", FullPrice),
])
def test_selector_maps_role_to_strategy(role, cls):
    assert isinstance(get_pricing_strategy(role), cls)


def test_unknown_role_falls_back_to_full_price():
    assert isinstance(get_pricing_strategy("alien"), FullPrice)
