# Nghiên cứu MySQL 8 và đối chiếu ORM (Spring Data JPA – SQLAlchemy 2.0)

## 1. Thiết kế quan hệ cơ sở dữ liệu Băng Tea
- **Khóa chính (Primary Key - PK):** Mỗi bảng đều có cột `id` tự tăng (`autoincrement=True`) để định danh duy nhất từng bản ghi.
- **Khóa ngoại (Foreign Key - FK):** Liên kết dữ liệu giữa các bảng và đảm bảo toàn vẹn tham chiếu (ví dụ `drinks.category_id -> categories.id`, `orders.user_id -> users.id`, `order_items.order_id -> orders.id` với `ondelete='CASCADE'`).
- **Bảng nối nhiều – nhiều (N–N):** Một món trong giỏ (`cart_items`) có thể chọn nhiều topping và một topping thuộc nhiều món trong giỏ, nên tách thành bảng trung gian `cart_item_toppings` gồm cặp khóa chính kép `(cart_item_id, topping_id)`.

## 2. Lợi ích khi sử dụng ORM
- Thao tác dữ liệu bằng đối tượng Python thay vì ghép chuỗi SQL thủ công, hạn chế lỗi cú pháp và chống tấn công SQL Injection.
- Dễ dàng chuyển đổi hệ quản trị CSDL giữa **SQLite** (lúc lập trình/kiểm thử) và **MySQL 8** (lúc nghiệm thu) chỉ qua biến môi trường `DATABASE_URL` mà không phải sửa nghiệp vụ.

## 3. Bảng đối chiếu Spring Data JPA và SQLAlchemy 2.0
| Thành phần / Khái niệm | Spring Data JPA (Java) | SQLAlchemy 2.0 (Python – Dự án Băng Tea) |
| :--- | :--- | :--- |
| Khai báo thực thể (Entity) | `@Entity`, `@Table` | Class kế thừa `DeclarativeBase` (`Base`) trong `app/models.py` |
| Khóa chính & Khóa ngoại | `@Id`, `@GeneratedValue`, `@JoinColumn` | `Column(Integer, primary_key=True)`, `ForeignKey(...)` |
| Quan hệ 1–N / N–1 | `@OneToMany`, `@ManyToOne` | `relationship(...)` kết hợp `ForeignKey` |
| Truy vấn dữ liệu | `JpaRepository` (`findAll`, `findById`) | `Session` (`db.query(...)`, `db.get(...)`, `db.add(...)`) |
| Cấu hình kết nối CSDL | `application.properties` | File `.env` và `app/config.py` (`DATABASE_URL`) |
| Tự động tạo bảng | `spring.jpa.hibernate.ddl-auto=update` | `Base.metadata.create_all(engine)` trong `app/main.py` |