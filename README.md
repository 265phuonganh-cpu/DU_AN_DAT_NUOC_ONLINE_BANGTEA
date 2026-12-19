# Băng Tea – Hệ thống đặt nước trực tuyến (v2.0)

Đồ án môn Công nghệ phần mềm, **Nhóm 10** – Trường Đại học Sư phạm Huế. Hỗ trợ hai hình thức **Nhận tại quầy (Takeaway)** và **Giao tận nơi miễn phí nội thành Huế**.

## Công nghệ

- Web & giao diện: Python 3.11+, FastAPI, Jinja2 (HTML phía server), Bootstrap 5
- Cơ sở dữ liệu: SQLAlchemy 2.0 ORM. Mặc định **SQLite**, đổi sang **MySQL 8** qua biến `DATABASE_URL`
- Xác thực: Session cookie, mật khẩu băm bằng bcrypt (hỗ trợ kiểm tra giới hạn 72 byte UTF-8)
- Kiểm thử: pytest (64 test tự động chạy trên SQLite trong bộ nhớ)

## Cài đặt và chạy nhanh

### Windows (CMD / PowerShell)

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Mở `http://localhost:8000` (API docs: `http://localhost:8000/docs`, kiểm tra sống: `http://localhost:8000/health`).

## Tài khoản và mã giảm giá mẫu

| Vai trò | Email | Mật khẩu |
|---|---|---|
| Khách hàng | khach@bangtea.vn | 123456 |
| Nhân viên | staff@bangtea.vn | staff123 |

Mã giảm giá: `WELCOME10` (giảm 10%, tối đa 20.000đ, đơn từ 50.000đ), `GIAM15` (giảm 15%, tối đa 15.000đ, đơn từ 80.000đ).

## Đổi sang MySQL 8

1. Chạy `database/create_mysql.sql` trong MySQL Workbench.
2. Sao chép `.env.example` thành `.env`, bỏ dấu `#` ở dòng `DATABASE_URL` và điền mật khẩu đúng.
3. Chạy lại `uvicorn app.main:app --reload`.

## Chạy kiểm thử tự động

```bash
pytest -v
```

## Quy ước Git & Jira

- Nhánh: `feature/CNPMNHOM10-<số>-<mô-tả>` (cũng hỗ trợ `docs/`, `test/`, `fix/`, `chore/`)
- Commit: `<loại>(CNPMNHOM10-<số>): nội dung`
- Cấm push thẳng lên `main`; mọi PR cần tối thiểu 1 approval (xem `docs/TASK_MAP.md` và `docs/quy-uoc-git.md`).

## Thành viên Nhóm 10

- **A – Phương Anh**: Trưởng nhóm, Scrum Master, đơn hàng, nhân viên, review, nghiệm thu
- **B – Hà Anh**: Tài khoản, xác thực, địa chỉ, thanh toán, lịch sử đơn
- **C – Linh**: Khung dự án (skeleton), cơ sở dữ liệu/ERD, menu, khuyến mãi, API thanh toán
- **D – Quỳnh**: Giao diện trang chủ, menu, chi tiết, xác nhận và theo dõi đơn
- **E – Đan**: Giỏ hàng, checkout, kiểm thử pytest, tài liệu và quy ước Git
