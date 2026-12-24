from fastapi.testclient import TestClient

from app.main import app
from tests.conftest import login
from tests.helpers import add_to_cart, place_order


def test_history_empty_then_listed(customer):
    assert 'chưa có đơn hàng' in customer.get('/orders').text
    add_to_cart(customer, note='Không đá')
    place_order(customer)
    assert 'Đơn #1' in customer.get('/orders').text


def test_order_detail_shows_note(customer):
    add_to_cart(customer, note='Không đá')
    place_order(customer)
    r = customer.get('/orders/1')
    assert r.status_code == 200 and 'Không đá' in r.text


def test_tracking_api_and_promotions_page(customer):
    add_to_cart(customer)
    place_order(customer)
    data = customer.get('/api/orders/1/tracking').json()
    assert data['status'] == 'PENDING' and data['current_index'] == 0
    assert 'WELCOME10' in customer.get('/promotions').text


def test_cannot_see_other_users_tracking(customer):
    add_to_cart(customer)
    place_order(customer)
    other = TestClient(app, follow_redirects=False)
    other.post('/register', data={'full_name': 'Binh', 'email': 'binh@mail.com', 'phone': '', 'password': '123456'})
    login(other, 'binh@mail.com', '123456')
    assert other.get('/orders/1').status_code == 404
    assert other.get('/api/orders/1/tracking').status_code == 404