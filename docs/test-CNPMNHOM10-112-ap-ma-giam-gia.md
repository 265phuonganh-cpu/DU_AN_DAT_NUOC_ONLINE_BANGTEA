# Biên bản kiểm thử tích hợp luồng áp mã giảm giá (CNPMNHOM10-112)

- **Mã Task Jira:** `CNPMNHOM10-112`
- **Người thực hiện:** Phạm Thị Khánh Linh (C)
- **Ngày kiểm thử:** 24/12/2026
- **Phạm vi kiểm tra:** Trang `/promotions` (`app/templates/menu/promotions.html`), trang `/checkout` (`app/templates/orders/checkout.html`), API `POST /api/promotions/validate` (`app/routers/orders.py`) và xử lý tạo đơn `POST /checkout`.

## Kết quả 6 kịch bản kiểm thử

| STT | Kịch bản kiểm thử | Kết quả mong đợi | Kết quả thực tế | Trạng thái |
| :-: | :--- | :--- | :--- | :-: |
| 1 | Mở `/promotions`, bấm **Sao chép mã** `WELCOME10` | Nút chuyển trạng thái đã sao chép, clipboard chứa đúng `WELCOME10` | Khớp mong đợi | **PASS** |
| 2 | Thêm món vào giỏ (`>= 50.000đ`), sang `/checkout` dán `WELCOME10` bấm **Áp dụng** | Hiện thông báo xanh, trừ đúng 10%, cập nhật **Giảm giá** và **Tổng cộng** | Khớp mong đợi | **PASS** |
| 3 | Kiểm tra `GIAM15` (đủ & chưa đủ `min_order`) và mã sai `KHONGCO` | Hợp lệ giảm 15% tối đa `15.000đ`; sai/chưa đủ điều kiện báo lỗi đỏ, giảm giá về `0đ` | Khớp mong đợi | **PASS** |
| 4 | Xóa trắng ô mã giảm giá rồi bấm **Áp dụng** | Xóa thông báo cũ, **Giảm giá** về `0đ`, **Tổng cộng** bằng **Tạm tính** | Khớp mong đợi | **PASS** |
| 5 | Áp mã `WELCOME10`, cố tình nhập SĐT sai (`123`) rồi bấm **Đặt hàng** | Form báo lỗi 400 nhưng giữ nguyên mã `WELCOME10` và tự động tính lại số tiền giảm | Khớp mong đợi | **PASS** |
| 6 | **Chống gian lận (F12):** Sửa giả `#total` trên trình duyệt thành `1.000đ` rồi bấm **Đặt hàng** | Trang xác nhận đơn lưu đúng tổng tiền thật sau giảm 10% do server tự tính lại từ DB | Khớp mong đợi | **PASS** |

## Kết luận rà soát code
- Script xử lý áp mã trong `app/templates/orders/checkout.html` đã xử lý đầy đủ các trường hợp biên (ô rỗng, kiểm tra `content-type` JSON khi hết phiên, `catch` lỗi mạng, tự kích hoạt lại `#apply-promo` sau lỗi form 400 và khôi phục nút submit khi Back).
- Không phát sinh lỗi cần chỉnh sửa thêm mã nguồn ứng dụng.