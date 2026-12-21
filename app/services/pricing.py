"""Quy tắc giá (docs/07-quy-tac-gia.md): dòng = (giá gốc + phụ phí size + topping) x số lượng."""

from app.constants import SIZE_SURCHARGE


def calculate_line_total(base_price: int, size: str, topping_prices, quantity: int) -> int:
    if size not in SIZE_SURCHARGE:
        raise ValueError(f'Invalid size: {size}')
    if quantity < 1:
        raise ValueError('quantity must be >= 1')
    return (base_price + SIZE_SURCHARGE[size] + sum(topping_prices)) * quantity
