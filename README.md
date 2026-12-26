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

- **Phương Anh**: Trưởng nhóm, Scrum Master, đơn hàng, nhân viên, review, nghiệm thu
- **Hà Anh**: Tài khoản, xác thực, địa chỉ, thanh toán, lịch sử đơn
- **Linh**: Khung dự án (skeleton), cơ sở dữ liệu/ERD, menu, khuyến mãi, API thanh toán
- **Quỳnh**: Giao diện trang chủ, menu, chi tiết, xác nhận và theo dõi đơn
- **Đan**: Giỏ hàng, checkout, kiểm thử pytest, tài liệu và quy ước Git


# Băng Tea – Hệ thống đặt nước online

## Giới thiệu

- **Nhóm:** 10
- **Đề tài:** Hệ thống đặt nước online tiệm trà sữa Băng Tea
- **Mô tả:** Băng Tea là website giúp khách của một tiệm trà sữa tại Huế đặt nước trực tuyến, nhận tại quầy hoặc giao miễn phí trong nội thành. Khách có thể đăng ký, đăng nhập, xem và tìm kiếm thực đơn, chọn size, topping, ghi chú và quản lý giỏ hàng. Hệ thống hỗ trợ áp mã giảm giá, chọn phương thức thanh toán (chuyển khoản và ví điện tử là mô phỏng), theo dõi đơn, xem lịch sử và đánh giá đồ uống. Nhân viên có trang riêng để cập nhật trạng thái đơn hàng.
- **Công nghệ:** Python 3.11+, FastAPI, Uvicorn, Jinja2, Bootstrap 5, SQLAlchemy 2.0, SQLite (mặc định) hoặc MySQL 8, pytest
- **Link Jira:** https://tranquynh09042007.atlassian.net/jira/software/projects/CNPMNHOM10/summary 
## Cài đặt và chạy

**Yêu cầu:** Git, Python 3.11 trở lên. MySQL 8 là tùy chọn.

**1. Tải mã nguồn**

```bash
git clone https://github.com/HADAN18/DU_AN_DAT_NUOC_ONLINE_BANGTEA.git
cd DU_AN_DAT_NUOC_ONLINE_BANGTEA
```

**2. Cài thư viện**

Windows:

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

macOS / Linux:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**3. Tạo cơ sở dữ liệu**

Với SQLite (mặc định) không cần làm gì: bảng và dữ liệu mẫu được tạo tự động khi chạy lần đầu.

Nếu dùng MySQL 8: chạy file `database/create_mysql.sql`, sao chép `.env.example` thành `.env`, bỏ dấu `#` ở dòng `DATABASE_URL` và điền đúng mật khẩu.

**4. Chạy chương trình**

```bash
uvicorn app.main:app --reload
```

Mở http://localhost:8000

**Tài khoản dùng thử**

| Vai trò | Tên đăng nhập | Mật khẩu |
|---|---|---|
| Khách hàng | khach@bangtea.vn | 123456 |
| Nhân viên | staff@bangtea.vn | staff123 |

## Thành viên

| Mã SV | Họ và tên | GitHub | Email commit | Vai trò |
|---|---|---|---|---|
| 25S1020005 | Đặng Phương Anh | 265phuonganh-cpu | 265phuonganh@gmail.com | Nhóm trưởng |
| 25S1020007 | Nguyễn Hà Anh | Hanh1342007 | 746sv2f557@privaterelay.appleid.com | Thành viên |
| 25S1020062 | Phạm Thị Khánh Linh | ptkhlinh276-glitch | ptkhlinh276@gmail.com | Thành viên |
| 25S1020091 | Trần Thị Như Quỳnh | tranquynh09042007-blip | tranquynh09042007@gmail.com | Thành viên |
| 25S1020017 | Lường Hạ Đan | HADAN18 | luongghadann@gmail.com | Thành viên |

## Phân công và đóng góp

| Mã SV | Họ và tên | Nhiệm vụ chính | PR tiêu biểu | Đóng góp (%) |
|---|---|---|---|---|
| 25S1020005 | Đặng Phương Anh | Quản lý repository, User Story, dịch vụ và API kiểm tra giỏ hàng, tạo đơn hàng, bảo vệ quyền xem đơn, sửa lỗi, review và nghiệm thu | #24, #27, #52, #61, #64, #65, #80, #81 | 100 |
| 25S1020007 | Nguyễn Hà Anh | Actor/Use Case, đăng ký, đăng nhập/đăng xuất, xử lý lỗi xác thực, xác thực đặt hàng, phương thức thanh toán, tài khoản, sổ địa chỉ, lịch sử đơn | #29, #44, #46, #60, #74, #78 | 100 |
| 25S1020062 | Phạm Thị Khánh Linh | ERD 11 bảng, khung dự án FastAPI, kết nối CSDL và dữ liệu mẫu, menu, tìm kiếm tiếng Việt, khuyến mãi, đánh giá, kiểm thử áp mã | #34, #37, #43, #53, #69, #75 | 100 |
| 25S1020091 | Trần Thị Như Quỳnh | Giao diện trang chủ, menu, chi tiết đồ uống, đăng ký/đăng nhập, xác nhận đơn, theo dõi và chi tiết đơn, trang ưu đãi, nghiên cứu công nghệ giao diện | #40, #41, #47, #55, #62, #71, #72, #73 | 100 |
| 25S1020017 | Lường Hạ Đan | Giỏ hàng (xem, thêm, sửa, xóa), checkout, kiểm thử pytest, README và quy ước Git | #39, #45, #56, #57, #66, #70 | 100 |

Ghi chú: Không có commit đẩy lên hộ. Các trường hợp merge hộ (người làm vẫn là tác giả commit):

- Commit 5f05968 (PR #46) và b8a7e2c (PR #54) là của 25S1020007, do 25S1020017 merge hộ.
- Commit e8fbe1c (PR #60), 3178230 (PR #67), ce552ce (PR #77), b88f413 (PR #78) và 0e6fb38 (PR #79) là của 25S1020007, do 25S1020005 merge hộ.
- Commit 19d2b4f (PR #49), 11a40cf (PR #62), 422ec95 (PR #71), 06b2b17 (PR #72) và 24d6d0d (PR #73) là của 25S1020091, do 25S1020005 merge hộ.
- Commit 7457790 (PR #17), 048bae6 (PR #23) và c5a22b2 (PR #69) là của 25S1020062, do 25S1020005 merge hộ.
- Commit 3d14c16 (PR #70) là của 25S1020017, do 25S1020005 merge hộ.
- Task CNPMNHOM10-95 và 101 không có commit riêng; mã do 25S1020017 viết, nằm trong cart.py (commit c36962b, PR #57).
- Mọi approve của các PR đều do em/nhóm trưởng Phương Anh đánh giá, review, và approve chính theo phân công đã thống nhất trong nhóm nên mọi thành viên vẫn được tính điểm bằng nhau/như nhau ở phần review code. 