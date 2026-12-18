# BĂNG TEA – HỆ THỐNG ĐẶT NƯỚC TRỰC TUYẾN

## 1. Giới thiệu

Băng Tea là dự án xây dựng hệ thống đặt nước trực tuyến, giúp khách hàng xem menu, lựa chọn đồ uống và quản lý đơn hàng.

Dự án được thực hiện trong khuôn khổ môn Công nghệ phần mềm, quản lý công việc bằng Jira và mã nguồn bằng GitHub.

## 2. Chức năng

Các chức năng dự kiến theo kế hoạch Sprint:

| Sprint | Nội dung |
|---|---|
| Sprint 0 | Khởi tạo dự án |
| Sprint 1 | Tài khoản (đăng ký, đăng nhập) và menu |
| Sprint 2 | Giỏ hàng |
| Sprint 3 | Đặt hàng và thanh toán |
| Sprint 4 | Lịch sử đơn hàng, ưu đãi/đánh giá, kiểm thử, hoàn thiện |

## 3. Công nghệ sử dụng

- Ngôn ngữ: Python 3.9 trở lên
- Framework: FastAPI, chạy bằng Uvicorn
- Kiểm thử: Pytest
- Quản lý công việc: Jira
- Quản lý mã nguồn: Git, GitHub
- Công cụ lập trình: Visual Studio Code

## 4. Cấu trúc thư mục

```
DU_AN_DAT_NUOC_ONLINE_BANGTEA/
├── app/               # Mã nguồn chính (FastAPI)
│   ├── __init__.py
│   └── main.py
├── tests/             # Các tệp kiểm thử
│   ├── __init__.py
│   └── test_main.py
├── database/          # Cơ sở dữ liệu, script CSDL
├── docs/              # Tài liệu dự án (gồm docs/testing/)
├── legacy/            # Code cũ, chỉ để tham khảo
├── .env.example       # Mẫu biến môi trường
├── .gitignore
├── pytest.ini         # Cấu hình pytest (chỉ chạy tests/)
├── requirements.txt   # Danh sách thư viện
└── README.md
```

Ghi chú: `legacy/` chứa code của phiên bản đầu tiên, không phát triển thêm. Bản gốc được lưu ở tag `legacy-v0`.

## 5. Hướng dẫn cài đặt và chạy

### Bước 1: Lấy mã nguồn

```bash
git clone https://github.com/HADAN18/DU_AN_DAT_NUOC_ONLINE_BANGTEA.git
cd DU_AN_DAT_NUOC_ONLINE_BANGTEA
```

### Bước 2: Tạo môi trường ảo và cài thư viện

Git Bash (Windows):

```bash
python -m venv venv
source venv/Scripts/activate
pip install -r requirements.txt
```

PowerShell (Windows):

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Bước 3: Tạo file cấu hình

Sao chép `.env.example` thành `.env` rồi điền giá trị thật (không đưa `.env` lên GitHub):

```bash
cp .env.example .env
```

### Bước 4: Chạy ứng dụng

```bash
uvicorn app.main:app --reload
```

- Ứng dụng: http://127.0.0.1:8000
- Tài liệu API (Swagger): http://127.0.0.1:8000/docs

### Bước 5: Chạy kiểm thử

```bash
pytest
```

## 6. Quy trình làm việc nhóm

- Không commit trực tiếp lên `main`. Mọi thay đổi đều qua Pull Request.
- Mỗi task Jira làm trên một nhánh riêng, đặt tên theo mẫu: `feature/CNPMNHOM10-<số>-<mô-tả-ngắn>` (hoặc `chore/...`, `fix/...`).
- Commit theo mẫu: `loại(CNPMNHOM10-<số>): nội dung`, ví dụ `feat(CNPMNHOM10-63): dung khung du an FastAPI`.
- Mỗi PR cần ít nhất 1 người khác review và Approve trước khi merge.
- Sau khi PR được merge, các thành viên chạy `git pull` ở nhánh `main` và `pip install -r requirements.txt` nếu có thư viện mới.
- Không đưa lên GitHub: `.env`, `venv/`, `__pycache__/`, file `*.db`, mật khẩu hoặc token thật.

## 7. Thành viên thực hiện

Nhóm 10 – Dự án Băng Tea.

| STT | Họ và tên |
|---|---|
| 1 | Đặng Phương Anh |
| 2 | Nguyễn Hà Anh |
| 3 | Lường Hạ Đan |
| 4 | Phạm Thị Khánh Linh |
| 5 | Trần Thị Như Quỳnh |

## 8. Mục đích

Xây dựng hệ thống đặt nước trực tuyến thân thiện, dễ sử dụng và đáp ứng nhu cầu đặt hàng của khách hàng.