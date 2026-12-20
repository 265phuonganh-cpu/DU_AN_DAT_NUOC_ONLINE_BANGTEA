from datetime import date

from app.models import Category, Drink, Promotion, Topping, User
from app.security import hash_password

CATEGORIES = ['Trà sữa', 'Trà trái cây', 'Cà phê', 'Đá xay']

DRINKS = [
    (1, 'Trà sữa trân châu đường đen', 'Trà đen đậm vị, sữa tươi, trân châu nấu đường đen dẻo thơm.', 35000),
    (1, 'Trà sữa Thái xanh', 'Trà Thái xanh thơm nhẹ, béo vừa phải, uống mát lạnh.', 32000),
    (1, 'Hồng trà sữa', 'Hồng trà truyền thống, vị chát nhẹ cân bằng với sữa.', 30000),
    (1, 'Trà sữa khoai môn', 'Khoai môn xay mịn, màu tím nhạt, béo ngậy.', 38000),
    (2, 'Trà đào cam sả', 'Trà đào thanh mát, cam tươi và hương sả dịu.', 38000),
    (2, 'Trà vải hoa hồng', 'Trà vải ngọt thanh, cánh hoa hồng thơm nhẹ.', 36000),
    (2, 'Trà dâu tằm', 'Dâu tằm chua ngọt, thêm đá lạnh sảng khoái.', 35000),
    (3, 'Cà phê sữa đá', 'Cà phê phin đậm đà với sữa đặc.', 25000),
    (3, 'Bạc xỉu', 'Nhiều sữa, ít cà phê, ngọt dịu dễ uống.', 28000),
    (4, 'Matcha đá xay', 'Matcha xay cùng sữa, phủ kem tươi.', 42000),
    (4, 'Socola đá xay', 'Socola đậm vị xay lạnh, thêm kem tươi.', 40000),
]

TOPPINGS = [
    ('Trân châu đen', 5000),
    ('Thạch dừa', 5000),
    ('Pudding trứng', 7000),
    ('Kem cheese', 10000),
]


def seed(db):
    """Nạp dữ liệu mẫu nếu cơ sở dữ liệu còn trống (tự chạy khi khởi động server)."""
    if db.query(Category).count():
        return
    cats = [Category(name=n) for n in CATEGORIES]
    db.add_all(cats)
    db.flush()
    for cat_index, name, desc, price in DRINKS:
        db.add(Drink(category_id=cats[cat_index - 1].id, name=name, description=desc, base_price=price))
    for name, price in TOPPINGS:
        db.add(Topping(name=name, price=price))
    db.add(Promotion(
        code='WELCOME10', discount_percent=10, max_discount=20000, min_order=50000,
        start_date=date(2026, 1, 1), end_date=date(2027, 12, 31)
    ))
    db.add(Promotion(
        code='GIAM15', discount_percent=15, max_discount=15000, min_order=80000,
        start_date=date(2026, 1, 1), end_date=date(2027, 12, 31)
    ))
    db.add(User(
        full_name='Khách Demo', email='khach@bangtea.vn', phone='0912345678',
        password_hash=hash_password('123456'), role='customer'
    ))
    db.add(User(
        full_name='Nhân Viên Băng Tea', email='staff@bangtea.vn', phone='0987654321',
        password_hash=hash_password('staff123'), role='staff'
    ))
    db.commit()