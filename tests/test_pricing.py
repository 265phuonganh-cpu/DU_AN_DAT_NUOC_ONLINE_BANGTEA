import pytest

from app.services.pricing import calculate_line_total


def test_size_m_two_toppings_two_cups():
    assert calculate_line_total(35000, 'M', [5000, 5000], 2) == 100000


def test_size_l_no_topping():
    assert calculate_line_total(35000, 'L', [], 1) == 45000


def test_size_s_has_no_surcharge():
    assert calculate_line_total(30000, 'S', [], 1) == 30000


def test_invalid_quantity():
    with pytest.raises(ValueError):
        calculate_line_total(35000, 'S', [], 0)


def test_invalid_size():
    with pytest.raises(ValueError):
        calculate_line_total(35000, 'XL', [], 1)
