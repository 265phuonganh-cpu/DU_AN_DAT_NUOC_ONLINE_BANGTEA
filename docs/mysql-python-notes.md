# Ghi chú nghiên cứu MySQL và kết nối CSDL bằng Python (Dự án Băng Tea)

## 1. Công nghệ và thư viện sử dụng
- **Hệ quản trị CSDL:** MySQL (CSDL `bangtea_db`, gồm 8 bảng định nghĩa trong `database/bangtea_schema.sql`).
- **Thư viện kết nối:** `mysql-connector-python` (trình điều khiển chính thức của MySQL cho Python).
- **Quản lý biến môi trường:** `python-dotenv` (đọc cấu hình từ file `.env`, tránh lưu mật khẩu trực tiếp trong mã nguồn).

### Lệnh cài đặt
```bash
pip install mysql-connector-python python-dotenv
```

## 2. Cấu hình biến môi trường (`.env` và `.env.example`)
- File `.env.example` được đẩy lên GitHub làm mẫu tên biến cho cả nhóm.
- Mỗi thành viên tự tạo file `.env` trên máy cá nhân (được khai báo trong `.gitignore` để không lộ mật khẩu):

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=mat_khau_mysql_cua_ban
DB_NAME=bangtea_db
```

## 3. Quy trình mở kết nối, đọc dữ liệu và đóng kết nối
Luôn đóng `cursor` và `connection` trong khối `finally` để tránh rò rỉ tài nguyên (connection leak):

```python
import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", 3306)),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "bangtea_db"),
    )

# Ví dụ đọc dữ liệu với fetchall() / fetchone()
conn = get_connection()
cursor = conn.cursor(dictionary=True)
try:
    cursor.execute("SELECT * FROM san_pham WHERE trang_thai = %s", ("con_hang",))
    danh_sach_sp = cursor.fetchall()
finally:
    cursor.close()
    conn.close()
```

## 4. Thao tác CRUD an toàn (Phòng tránh SQL Injection)
Tuyệt đối **không nối chuỗi** trực tiếp biến người dùng nhập vào câu lệnh SQL. Luôn dùng **Parameterized Query (`%s`)**:

```python
# CREATE (Thêm sản phẩm)
cursor.execute(
    "INSERT INTO san_pham (ten_sp, gia_ban, danh_muc_id) VALUES (%s, %s, %s)",
    ("Trà sữa trân châu", 35000, 1)
)

# READ (Tìm 1 bản ghi)
cursor.execute("SELECT * FROM san_pham WHERE id = %s", (1,))
sp = cursor.fetchone()

# UPDATE (Cập nhật giá)
cursor.execute("UPDATE san_pham SET gia_ban = %s WHERE id = %s", (38000, 1))

# DELETE (Xóa bản ghi)
cursor.execute("DELETE FROM san_pham WHERE id = %s", (1,))
```

## 5. Xử lý giao dịch (`commit` và `rollback`)
Khi một nghiệp vụ cần ghi đồng thời vào nhiều bảng (ví dụ: tạo **đơn hàng** và lưu **chi tiết đơn hàng / topping**), cần bọc trong `try...except` để đảm bảo tính toàn vẹn dữ liệu: thành công hết mới `commit()`, gặp lỗi ở bất kỳ bước nào thì `rollback()` hoàn tác toàn bộ.

```python
conn = get_connection()
cursor = conn.cursor()
try:
    # 1. Thêm đơn hàng mới
    cursor.execute(
        "INSERT INTO don_hang (nguoi_dung_id, tong_tien, trang_thai) VALUES (%s, %s, %s)",
        (1, 45000, "cho_xac_nhan")
    )
    don_hang_id = cursor.lastrowid

    # 2. Thêm chi tiết đơn hàng / topping gắn với đơn hàng vừa tạo
    cursor.execute(
        "INSERT INTO chi_tiet_don_hang (don_hang_id, san_pham_id, so_luong, don_gia) VALUES (%s, %s, %s, %s)",
        (don_hang_id, 2, 1, 45000)
    )

    # Lưu toàn bộ thay đổi khi cả 2 bước thành công
    conn.commit()
except mysql.connector.Error as err:
    # Hoàn tác toàn bộ nếu có lỗi phát sinh
    conn.rollback()
    print("Lỗi giao dịch, đã rollback:", err)
finally:
    cursor.close()
    conn.close()
```

## 6. Lưu ý triển khai cho nhóm Băng Tea
- Chạy file `database/bangtea_schema.sql` trên MySQL trước khi chạy ứng dụng.
- Không commit file `.env` lên GitHub.
- Thống nhất sử dụng `dictionary=True` ở `cursor` để truy cập dữ liệu theo tên cột (ví dụ `row["ten_sp"]`), tránh nhầm lẫn thứ tự cột.