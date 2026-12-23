
from fastapi.testclient import TestClient

from app.main import app
from app.models import Address, CartItem, Drink, Order
from tests.conftest import login
from tests.helpers import add_to_cart, place_order


def test_place_order_success_preserves_note(customer, db):
    add_to_cart(customer, note='Ít đá, 50% đường')
    r = place_order(customer)
    assert r.status_code == 303 and r.headers['location'] == '/orders/1/confirmation'
    db.expire_all()
    order = db.get(Order, 1)
    assert order.subtotal == 100000 and order.total == 100000 and order.status == 'PENDING'
    assert order.items[0].note == 'Ít đá, 50% đường'
    assert order.items[0].toppings_text == 'Trân châu đen, Thạch dừa'
    assert db.query(CartItem).count() == 0


def test_place_pickup_order_does_not_save_address(customer, db):
    add_to_cart(customer)
    r = place_order(customer, fulfillment_type='PICKUP', address_line='', save_address='1')
    assert r.status_code == 303
    db.expire_all()
    order = db.get(Order, 1)
    assert order.fulfillment_type == 'PICKUP'
    assert 'quầy Băng Tea' in order.address_line
    assert db.query(Address).count() == 0


def test_empty_cart_cannot_checkout(customer):
    assert place_order(customer).status_code == 400
    assert customer.get('/checkout').status_code == 303


def test_invalid_phone_rejected(customer, db):
    add_to_cart(customer)
    r = place_order(customer, phone='123')
    assert r.status_code == 400 and 'Số điện thoại không hợp lệ' in r.text
    assert db.query(Order).count() == 0 and db.query(CartItem).count() == 1


def test_valid_promo_code(customer, db):
    add_to_cart(customer)
    assert customer.post('/api/promotions/validate', json={'code': 'welcome10'}).json() == {
        'discount': 10000,
        'total': 90000
    }
    place_order(customer, promotion_code='WELCOME10')
    db.expire_all()
    assert db.get(Order, 1).total == 90000


def test_promo_below_minimum_rejected(customer, db):
    add_to_cart(customer, size='S', quantity=1, topping_ids=())
    assert customer.post('/api/promotions/validate', json={'code': 'WELCOME10'}).status_code == 400
    assert place_order(customer, promotion_code='WELCOME10').status_code == 400


def test_unknown_promo_code(customer):
    add_to_cart(customer)
    assert customer.post('/api/promotions/validate', json={'code': 'KHONGCO'}).status_code == 400


def test_pay_bank_order_once(customer, db):
    add_to_cart(customer)
    place_order(customer, payment_method='BANK')
    customer.post('/orders/1/pay')
    db.expire_all()
    assert db.get(Order, 1).payment_status == 'PAID'
    customer.post('/orders/1/pay')
    db.expire_all()
    assert db.get(Order, 1).payment_status == 'PAID'


def test_cod_order_cannot_be_paid_online(customer, db):
    add_to_cart(customer)
    place_order(customer)
    customer.post('/orders/1/pay')
    db.expire_all()
    assert db.get(Order, 1).payment_status == 'UNPAID'


def test_cannot_see_other_users_order(customer):
    add_to_cart(customer)
    place_order(customer)
    other = TestClient(app, follow_redirects=False)
    other.post('/register', data={
        'full_name': 'Binh',
        'email': 'binh@mail.com',
        'phone': '',
        'password': '123456'
    })
    login(other, 'binh@mail.com', '123456')
    assert other.get('/orders/1/confirmation').status_code == 404


def test_order_keeps_snapshot_when_price_changes(customer, db):
    add_to_cart(customer)
    place_order(customer)
    db.get(Drink, 1).base_price = 99000
    db.commit()
    db.expire_all()
    assert db.get(Order, 1).total == 100000
