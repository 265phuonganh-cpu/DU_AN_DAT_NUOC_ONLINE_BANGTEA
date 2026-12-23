
from app.constants import (
    ALLOWED_TRANSITIONS,
    FULFILLMENT_LABELS,
    PAYMENT_LABELS,
    STATUS_LABELS,
    STATUS_STEPS,
)

from app.models import Order, OrderItem, Promotion

from app.services.cart_service import (
    get_cart_items,
    serialize_cart,
    serialize_item,
    validate_cart,
)

from app.services.promotion import calculate_discount

from app.services.validators import clean_phone, validate_checkout


PICKUP_ADDRESS_TEXT = 'Nhận tại quầy Băng Tea (Takeaway)'


class OrderError(Exception):
    def __init__(self, errors):
        super().__init__('; '.join(errors))
        self.errors = errors


def preview_discount(db, subtotal, code):
    """Trả số tiền giảm và promotion."""

    code = (code or '').strip().upper()

    promo = db.query(Promotion).filter(
        Promotion.code == code
    ).first()

    return calculate_discount(promo, subtotal), promo


def create_order(
    db,
    user,
    receiver_name,
    phone,
    address_line,
    payment_method,
    promotion_code='',
    fulfillment_type='DELIVERY'
):
    """Tạo đơn và xóa giỏ trong cùng một transaction."""

    fulfillment_type = (
        fulfillment_type or 'DELIVERY'
    ).strip().upper()

    items = get_cart_items(db, user.id)

    errors = (
        validate_checkout(
            receiver_name,
            phone,
            address_line,
            payment_method,
            fulfillment_type
        )
        + validate_cart(items)
    )

    if errors:
        raise OrderError(errors)

    subtotal = serialize_cart(items)['subtotal']

    discount, promo_id = 0, None

    if (promotion_code or '').strip():
        try:
            discount, promo = preview_discount(
                db, subtotal, promotion_code
            )
        except ValueError as e:
            raise OrderError([str(e)])

        promo_id = promo.id

    final_address = (
        PICKUP_ADDRESS_TEXT
        if fulfillment_type == 'PICKUP'
        else address_line.strip()
    )

    order = Order(
        user_id=user.id,
        fulfillment_type=fulfillment_type,
        receiver_name=receiver_name.strip(),
        phone=clean_phone(phone),
        address_line=final_address,
        subtotal=subtotal,
        discount=discount,
        total=subtotal - discount,
        promotion_id=promo_id,
        payment_method=payment_method,
        payment_status='UNPAID',
        status='PENDING',
    )

    for it in items:
        order.items.append(
            OrderItem(
                drink_id=it.drink_id,
                drink_name=it.drink.name,
                size=it.size,
                quantity=it.quantity,
                toppings_text=', '.join(
                    t.name for t in it.toppings
                ),
                note=it.note,
                unit_price=serialize_item(it)['unit_price'],
            )
        )

    db.add(order)

    for it in items:
        db.delete(it)

    db.commit()
    db.refresh(order)

    return order


def tracking_info(order):
    """Dữ liệu cho dòng thời gian theo dõi đơn."""

    if order.status == 'CANCELLED':
        return {
            'status': 'CANCELLED',
            'steps': [],
            'current_index': -1
        }

    return {
        'status': order.status,
        'steps': STATUS_STEPS,
        'current_index': STATUS_STEPS.index(order.status)
    }
