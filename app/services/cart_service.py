from app.models import CartItem
from app.services.pricing import calculate_line_total


def get_cart_items(db, user_id):
    return db.query(CartItem).filter(CartItem.user_id == user_id).order_by(CartItem.id).all()


def serialize_item(item):
    unit = calculate_line_total(item.drink.base_price, item.size, [t.price for t in item.toppings], 1)
    return {
        'id': item.id,
        'drink_id': item.drink_id,
        'drink_name': item.drink.name,
        'image_url': item.drink.image_url,
        'category_id': item.drink.category_id,
        'size': item.size,
        'quantity': item.quantity,
        'note': item.note,
        'toppings': [{'id': t.id, 'name': t.name, 'price': t.price} for t in item.toppings],
        'unit_price': unit,
        'line_total': unit * item.quantity,
    }


def serialize_cart(items):
    data = [serialize_item(i) for i in items]
    return {'items': data, 'subtotal': sum(i['line_total'] for i in data)}


def validate_cart(items):
    """Task 45: kiểm tra giỏ hàng, trả danh sách lỗi (rỗng nếu hợp lệ)."""
    errors = []
    if not items:
        errors.append('Giỏ hàng đang trống')
    for it in items:
        if not it.drink.is_available:
            errors.append(f'{it.drink.name} hiện đã hết')
        if it.quantity < 1 or it.quantity > 20:
            errors.append(f'Số lượng {it.drink.name} không hợp lệ (1–20)')
    return errors