from app.models import User


def register(client, email='an@mail.com', password='123456', name='An Nguyen'):
    return client.post('/register', data={'full_name': name, 'email': email, 'phone': '', 'password': password})


def test_register_page_loads(client):
    r = client.get('/register')
    assert r.status_code == 200 and 'Tạo tài khoản' in r.text


def test_register_success(client, db):
    r = register(client)
    assert r.status_code == 303 and r.headers['location'] == '/login'
    user = db.query(User).filter(User.email == 'an@mail.com').first()
    assert user is not None and user.password_hash != '123456'


def test_register_duplicate_email(client):
    register(client)
    assert register(client).status_code == 400


def test_register_short_password(client):
    assert register(client, password='123').status_code == 400


def test_register_utf8_password_over_72_bytes(client):
    assert register(client, password='â' * 40).status_code == 400  # 80 bytes UTF-8


def test_login_success_and_post_logout(client):
    register(client)
    r = client.post('/login', data={'email': 'an@mail.com', 'password': '123456'})
    assert r.status_code == 303
    # Sprint 1: chưa có router /cart (Task 49, Sprint 2) nên kiểm tra thanh điều hướng ở trang chủ.
    # Sprint 2: thay bằng client.get('/cart').status_code == 200 (sau đăng nhập) và == 303 (sau đăng xuất).
    assert 'Đăng xuất' in client.get('/').text
    assert client.post('/logout').status_code == 303
    assert 'Đăng xuất' not in client.get('/').text


def test_login_wrong_password(client):
    register(client)
    assert client.post('/login', data={'email': 'an@mail.com', 'password': 'sai'}).status_code == 401


def test_login_unknown_email_same_message(client):
    r = client.post('/login', data={'email': 'khong-co@mail.com', 'password': '123456'})
    assert r.status_code == 401 and 'Sai email hoặc mật khẩu' in r.text


def test_not_logged_in_has_no_logout_link(client):
    # Sprint 1: thay cho test_cart_requires_login (chưa có /cart).
    # Sprint 2: đổi thành r = client.get('/cart'); assert r.status_code == 303 and r.headers['location'].startswith('/login?next=')
    assert 'Đăng xuất' not in client.get('/').text
