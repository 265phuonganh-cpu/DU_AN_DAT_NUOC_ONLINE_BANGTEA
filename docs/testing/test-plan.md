# Kế hoạch kiểm thử – Băng Tea

## 1. Các loại kiểm thử

| Loại | Mục đích | Công cụ | Ví dụ |
|---|---|---|---|
| Unit test | Kiểm tra 1 hàm riêng lẻ | pytest | Hàm tính giá trong pricing.py |
| Integration test | Kiểm tra luồng qua API và CSDL | pytest + FastAPI TestClient | Đăng ký rồi đăng nhập |
| Manual test | Người kiểm tra thủ công theo kịch bản | Trình duyệt | TC01–TC18 |

## 2. Công cụ và môi trường

- pytest chạy từ thư mục gốc của dự án: `pytest -v`
- TestClient (httpx) gọi ứng dụng mà không cần bật server
- CSDL khi test là SQLite trong bộ nhớ (RAM), không đụng tới `bangtea.db` thật
- Mỗi test chạy trên dữ liệu mẫu (seed) mới

## 3. Phạm vi theo Sprint

| Sprint | Nội dung test | Số test tích lũy |
|---|---|---|
| 0 | Kiểm tra /health | 1 |
| 1 | Đăng ký, đăng nhập, hiển thị menu, tính giá | 19 |
| 2 | Giỏ hàng, tìm kiếm tiếng Việt | 32 |
| 3 | Đặt hàng, khuyến mãi | 52 |
| 4 | Tài khoản, lịch sử, đánh giá, nhân viên | 64 |

## 4. Tiêu chí đạt

Cuối mỗi Sprint: 100% test pass trước khi Complete Sprint trên Jira.

## 5. Mẫu báo lỗi (Bug Report)

| Mục | Nội dung |
|---|---|
| Mã lỗi | BUG-01 |
| Tiêu đề | (mô tả ngắn) |
| Môi trường | Windows/macOS, trình duyệt, nhánh |
| Các bước tái hiện | 1. ... 2. ... 3. ... |
| Kết quả mong đợi | ... |
| Kết quả thực tế | ... |
| Mức độ | Nghiêm trọng / Trung bình / Nhẹ |
| Người báo / Người sửa | ... |
| Ảnh chụp màn hình | (đính kèm) |
