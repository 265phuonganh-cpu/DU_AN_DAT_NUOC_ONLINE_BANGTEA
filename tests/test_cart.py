
from fastapi.testclient import TestClient

from app.main import app
from app.models import CartItem, Drink
from tests.conftest import login
from tests.helpers import add_to_cart


def test_add_item_and_total(customer, db):
    add_to_cart(customer)
    r = customer.get('/cart')
    assert r.status_code == 200 and '100.000đ' in r.text


def test_same_item_is_merged(customer, db):
    add_to_cart(customer, quantity=1)
    add_to_cart(customer, quantity=2)
    db.expire_all()
    items = db.query(CartItem).all()
    assert len(items) == 1 and items[0].quantity == 3


def test_merge_over_20_shows_warning(customer, db):
    add_to_cart(customer, quantity=15)
    add_to_cart(customer, quantity=10)
    r = customer.get('/cart')
    assert 'tối đa 20 ly' in r.text
    db.expire_all()
    assert db.query(CartItem).first().quantity == 20


def test_invalid_size_rejected(customer, db):
    customer.post('/cart/add', data={
        'drink_id': 1, 'size': 'XL', 'quantity': '1'
    })
    assert db.query(CartItem).count() == 0


def test_non_numeric_quantity_handled(customer, db):
    add_to_cart(customer, quantity=2)
    item_id = db.query(CartItem).first().id
    r = customer.post(
        f'/cart/{item_id}/update',
        data={'quantity': 'abc'}
    )
    assert r.status_code == 303
    db.expire_all()
    assert db.get(CartItem, item_id).quantity == 2


def test_update_and_delete(customer, db):
    add_to_cart(customer, quantity=1)
    item_id = db.query(CartItem).first().id

    customer.post(
        f'/cart/{item_id}/update',
        data={'quantity': '4'}
    )
    db.expire_all()
    assert db.get(CartItem, item_id).quantity == 4

    customer.post(f'/cart/{item_id}/delete')
    db.expire_all()
    assert db.query(CartItem).count() == 0


def test_cannot_touch_other_users_item(customer, db):
    add_to_cart(customer, quantity=1)
    item_id = db.query(CartItem).first().id

    other = TestClient(app, follow_redirects=False)
    other.post('/register', data={
        'full_name': 'Binh',
        'email': 'binh@mail.com',
        'phone': '',
        'password': '123456'
    })
    login(other, 'binh@mail.com', '123456')

    assert other.post(
        f'/cart/{item_id}/delete'
    ).status_code == 404


def test_validate_api_and_unavailable_drink(customer, db):
    assert customer.get(
        '/api/cart/validate'
    ).json()['valid'] is False

    add_to_cart(customer)

    assert customer.get(
        '/api/cart/validate'
    ).json() == {'valid': True, 'errors': []}

    db.get(Drink, 1).is_available = False
    db.commit()

    assert customer.get(
        '/api/cart/validate'
    ).json()['valid'] is False


def test_add_requires_login(client):
    r = client.post('/cart/add', data={
        'drink_id': 1,
        'size': 'S',
        'quantity': '1'
    })

    assert r.status_code == 303
    assert r.headers['location'].startswith('/login?next=')
