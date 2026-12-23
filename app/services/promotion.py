from datetime import date


def calculate_discount(promo, subtotal: int, today: date | None = None) -> int:
    """Trả số tiền được giảm, hoặc ném ValueError kèm lý do tiếng Việt nếu mã không dùng được."""
    today = today or date.today()
    if promo is None or not promo.is_active:
        raise ValueError('Mã giảm giá không hợp lệ')
    if not (promo.start_date <= today <= promo.end_date):
        raise ValueError('Mã giảm giá đã hết hạn hoặc chưa đến ngày áp dụng')
    if subtotal < promo.min_order:
        raise ValueError(f'Đơn hàng chưa đạt giá trị tối thiểu {promo.min_order:,}đ'.replace(',', '.'))
    discount = subtotal * promo.discount_percent // 100
    return min(discount, promo.max_discount)