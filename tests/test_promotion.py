
from datetime import date
from types import SimpleNamespace

import pytest

from app.services.promotion import calculate_discount
from app.services.validators import validate_checkout, validate_register


PROMO = SimpleNamespace(
    is_active=True,
    discount_percent=10,
    max_discount=20000,
    min_order=50000,
    start_date=date(2026, 1, 1),
    end_date=date(2026, 12, 31),
)


def test_discount_percent():
    assert calculate_discount(PROMO, 100000, date(2026, 6, 1)) == 10000


def test_discount_is_capped():
    assert calculate_discount(PROMO, 500000, date(2026, 6, 1)) == 20000


def test_expired_code():
    with pytest.raises(ValueError):
        calculate_discount(PROMO, 100000, date(2027, 1, 1))


def test_inactive_code():
    inactive = SimpleNamespace(**{**PROMO.__dict__, 'is_active': False})
    with pytest.raises(ValueError):
        calculate_discount(inactive, 100000, date(2026, 6, 1))


def test_below_minimum_order():
    with pytest.raises(ValueError):
        calculate_discount(PROMO, 30000, date(2026, 6, 1))


def test_unknown_code():
    with pytest.raises(ValueError):
        calculate_discount(None, 100000)


def test_checkout_validation_delivery():
    assert validate_checkout(
        'An Nguyen', '0912345678', '12 Le Loi, Hue', 'COD', 'DELIVERY'
    ) == []
    assert validate_checkout('A', '123', 'ngan', 'XYZ', 'DELIVERY') != []


def test_checkout_validation_pickup():
    assert validate_checkout('An Nguyen', '0912345678', '', 'COD', 'PICKUP') == []


def test_register_validation_utf8_bytes():
    assert validate_register('An Nguyen', 'an@mail.com', '', '123456') == []
    assert validate_register('An Nguyen', 'an@mail.com', '', 'â' * 40) != []
