
import re

from app.constants import FULFILLMENT_TYPES, PAYMENT_METHODS

PHONE_RE = re.compile(r'^(0|\+84)\d{9}$')
EMAIL_RE = re.compile(r'^[^@\s]+@[^@\s]+\.[^@\s]+$')


def clean_phone(value) -> str:
    return (value or '').strip().replace(' ', '').replace('.', '')


def validate_register(full_name, email, phone, password):
    errors = []

    if len((full_name or '').strip()) < 2:
        errors.append('Họ tên phải có ít nhất 2 ký tự')

    if not EMAIL_RE.match((email or '').strip()):
        errors.append('Email không hợp lệ')

    phone_clean = clean_phone(phone)

    if phone_clean and not PHONE_RE.match(phone_clean):
        errors.append(
            'Số điện thoại không hợp lệ (ví dụ 0912345678)'
        )

    pw = password or ''

    if len(pw) < 6:
        errors.append('Mật khẩu phải có ít nhất 6 ký tự')

    if len(pw.encode('utf-8')) > 72:
        errors.append('Mật khẩu quá dài (tối đa 72 byte UTF-8)')

    return errors


def validate_checkout(receiver_name, phone, address_line,
                      payment_method, fulfillment_type='DELIVERY'):
    errors = []

    if fulfillment_type not in FULFILLMENT_TYPES:
        errors.append('Hình thức nhận hàng không hợp lệ')

    if len((receiver_name or '').strip()) < 2:
        errors.append('Vui lòng nhập tên người nhận')

    if not PHONE_RE.match(clean_phone(phone)):
        errors.append(
            'Số điện thoại không hợp lệ (ví dụ 0912345678)'
        )

    if fulfillment_type == 'DELIVERY' and len(
        (address_line or '').strip()
    ) < 10:
        errors.append(
            'Địa chỉ giao hàng cần ghi rõ (ít nhất 10 ký tự)'
        )

    if payment_method not in PAYMENT_METHODS:
        errors.append('Phương thức thanh toán không hợp lệ')

    return errors
