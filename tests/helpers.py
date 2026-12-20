def add_to_cart(client, drink_id=1, size='M', quantity=2, topping_ids=('1', '2'), note=''):
    """Món 1 (35.000đ), size M (+5.000), 2 topping (+10.000) x 2 ly = 100.000đ."""
    r = client.post('/cart/add', data={
        'drink_id': drink_id,
        'size': size,
        'quantity': str(quantity),
        'topping_ids': list(topping_ids),
        'note': note,
    })
    assert r.status_code == 303
    return r


CHECKOUT = {
    'fulfillment_type': 'DELIVERY',
    'receiver_name': 'Nguyễn Văn An',
    'phone': '0912345678',
    'address_line': '12 Lê Lợi, Phú Hội, Huế',
    'payment_method': 'COD',
    'promotion_code': '',
}


def place_order(client, **overrides):
    return client.post('/checkout', data={**CHECKOUT, **overrides})
