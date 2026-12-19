from datetime import datetime, timedelta, timezone

VN_TZ = timezone(timedelta(hours=7))


def vn_now() -> datetime:
    """Trả thời gian hiện tại theo giờ Việt Nam (UTC+7), dùng chung cho SQLite và MySQL."""
    return datetime.now(VN_TZ).replace(tzinfo=None)


SIZE_SURCHARGE = {'S': 0, 'M': 5000, 'L': 10000}

STATUS_STEPS = ['PENDING', 'CONFIRMED', 'PREPARING', 'DELIVERING', 'COMPLETED']
STATUS_LABELS = {
    'PENDING': 'Chờ xác nhận',
    'CONFIRMED': 'Đã xác nhận',
    'PREPARING': 'Đang pha chế',
    'DELIVERING': 'Đang giao / Chờ nhận',
    'COMPLETED': 'Hoàn thành',
    'CANCELLED': 'Đã hủy',
}

PAYMENT_METHODS = ('COD', 'BANK', 'EWALLET')
PAYMENT_LABELS = {
    'COD': 'Thanh toán khi nhận hàng / tại quầy',
    'BANK': 'Chuyển khoản ngân hàng (mô phỏng)',
    'EWALLET': 'Ví điện tử (mô phỏng)',
}

FULFILLMENT_TYPES = ('DELIVERY', 'PICKUP')
FULFILLMENT_LABELS = {
    'DELIVERY': 'Giao tận nơi (Miễn phí nội thành Huế)',
    'PICKUP': 'Nhận tại quầy Băng Tea (Takeaway)',
}

# Quy tắc chuyển trạng thái hợp lệ (Task 165)
ALLOWED_TRANSITIONS = {
    'PENDING': ['CONFIRMED', 'CANCELLED'],
    'CONFIRMED': ['PREPARING', 'CANCELLED'],
    'PREPARING': ['DELIVERING'],
    'DELIVERING': ['COMPLETED'],
}