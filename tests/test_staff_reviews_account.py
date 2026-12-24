from app.models import Address, Order, Review
from tests.helpers import add_to_cart, place_order


def make_order(customer, note='', **kwargs):
    add_to_cart(customer, note=note)
    place_order(customer, **kwargs)


def test_staff_only_fixture_uses_memory_db(staff):
    # Kiểm chứng fixture staff độc lập vẫn sử dụng SQLite RAM.
    assert staff.get('/staff/orders').status_code == 200


def test_customer_cannot_open_staff_page(customer):
    assert customer.get('/staff/orders').status_code == 403


def test_staff_sees_toppings_and_note(customer, staff):
    make_order(customer, note='Ít ngọt, nhiều đá')
    html = staff.get('/staff/orders').text

    assert 'Trân châu đen' in html
    assert 'Ít ngọt, nhiều đá' in html


def test_staff_status_flow_and_cod_paid(customer, staff, db):
    make_order(customer)

    for nxt in ('CONFIRMED', 'PREPARING', 'DELIVERING', 'COMPLETED'):
        staff.post('/staff/orders/1/status', data={'status': nxt})
        db.expire_all()
        assert db.get(Order, 1).status == nxt

    assert db.get(Order, 1).payment_status == 'PAID'


def test_staff_cannot_skip_steps(customer, staff, db):
    make_order(customer)

    staff.post('/staff/orders/1/status', data={'status': 'COMPLETED'})
    db.expire_all()

    assert db.get(Order, 1).status == 'PENDING'


def test_cancel_paid_order_shows_refund_warning(customer, staff):
    make_order(customer, payment_method='BANK')

    customer.post('/orders/1/pay')
    staff.post('/staff/orders/1/status', data={'status': 'CANCELLED'})

    assert 'hoàn tiền' in staff.get('/staff/orders').text


def test_review_rules(customer, staff, db):
    make_order(customer)

    data = {
        'order_id': 1,
        'drink_id': 1,
        'rating': 5,
        'comment': 'Ngon',
    }

    # Đơn chưa hoàn thành: không được đánh giá.
    customer.post('/reviews', data=data)
    assert db.query(Review).count() == 0

    # Chuyển đơn qua đầy đủ các trạng thái hợp lệ.
    for nxt in ('CONFIRMED', 'PREPARING', 'DELIVERING', 'COMPLETED'):
        staff.post('/staff/orders/1/status', data={'status': nxt})

    # Đánh giá ngoài khoảng 1–5 sao: bị từ chối.
    customer.post('/reviews', data={**data, 'rating': 6})
    assert db.query(Review).count() == 0

    # Đánh giá hợp lệ.
    customer.post('/reviews', data=data)

    # Đánh giá trùng: không được tạo thêm.
    customer.post('/reviews', data=data)

    assert db.query(Review).count() == 1
    assert 'Ngon' in customer.get('/menu/1').text


def test_address_book_and_profile(customer, db):
    base = {
        'receiver_name': 'An',
        'phone': '0912345678',
        'address_line': '12 Le Loi, Hue',
    }

    # Thêm địa chỉ đầu tiên.
    customer.post('/account/addresses', data=base)

    # Thêm địa chỉ thứ hai và đặt làm mặc định.
    customer.post(
        '/account/addresses',
        data={
            **base,
            'address_line': '99 Hung Vuong, Hue',
            'is_default': '1',
        },
    )

    db.expire_all()
    addresses = db.query(Address).order_by(Address.id).all()

    assert len(addresses) == 2
    assert [a.is_default for a in addresses] == [False, True]

    # Xóa địa chỉ mặc định, địa chỉ còn lại phải được đặt mặc định.
    customer.post(f'/account/addresses/{addresses[1].id}/delete')
    db.expire_all()

    assert db.query(Address).first().is_default is True

    # Cập nhật hồ sơ khách hàng.
    customer.post(
        '/account',
        data={
            'full_name': 'Tên Mới',
            'phone': '0900000000',
        },
    )

    assert 'Tên Mới' in customer.get('/account').text 