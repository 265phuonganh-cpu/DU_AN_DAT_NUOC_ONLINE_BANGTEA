# KIỂM THỬ CHỨC NĂNG ĐĂNG KÝ VÀ ĐĂNG NHẬP

## 1. Mục tiêu
Kiểm tra chức năng đăng ký tài khoản và đăng nhập của khách hàng trên hệ thống Băng Tea.

## 2. Các trường hợp kiểm thử

| Mã | Trường hợp kiểm thử | Kết quả mong đợi |
|---|---|---|
| TC01 | Đăng ký với thông tin hợp lệ | Đăng ký thành công | Đạt
| TC02 | Đăng ký bằng email đã tồn tại | Hiển thị thông báo lỗi | Đạt
| TC03 | Đăng ký khi bỏ trống thông tin bắt buộc | Yêu cầu bổ sung thông tin | Đạt
| TC04 | Đăng nhập với tài khoản và mật khẩu đúng | Đăng nhập thành công | Đạt
| TC05 | Đăng nhập với mật khẩu sai | Hiển thị thông báo lỗi | Đạt
| TC06 | Đăng nhập với tài khoản không tồn tại | Từ chối đăng nhập | Đạt

## 3. Quy trình thực hiện
1. Chuẩn bị dữ liệu kiểm thử.
2. Thực hiện từng trường hợp kiểm thử.
3. Đối chiếu kết quả thực tế với kết quả mong đợi.
4. Ghi nhận lỗi nếu phát hiện.
5. Báo cáo kết quả kiểm thử.

## 4. Kết quả kiểm thử

Trạng thái thực hiện: Chưa thực hiện.

Kết quả thực tế: Sẽ được cập nhật sau khi chạy kiểm thử.

## 5. Kết luận
Các trường hợp trên được sử dụng để đánh giá tính chính xác của chức năng đăng ký và đăng nhập trong hệ thống Băng Tea.
## Test case thủ công bổ sung (Task 155)

| ID | Mô tả | Các bước | Kết quả mong đợi | Kết quả thực tế | Đạt? |
|---|---|---|---|---|---|
| TC010 | Đăng ký hợp lệ | Vào /register, nhập họ tên, email mới, mật khẩu 123456, bấm Đăng ký | Chuyển sang trang /login | Đạt | |
| TC011 | Đăng ký trùng email | Đăng ký lại bằng đúng email ở TC-A01 | Báo lỗi email đã tồn tại, ở lại trang đăng ký | Đạt | |
| TC012 | Mật khẩu quá ngắn | Nhập mật khẩu 3 ký tự (ví dụ 123) | Báo lỗi | Đạt | |
| TC013 | Mật khẩu quá dài | Nhập mật khẩu tiếng Việt có dấu 40 ký tự (vượt 72 byte) | Báo lỗi | Đạt | |
| TC014 | Đăng nhập đúng | Vào /login, nhập email và mật khẩu đúng | Chuyển trang, thanh điều hướng hiện "Đăng xuất" ngay | Đạt | |
| TC015 | Sai mật khẩu | Nhập đúng email, sai mật khẩu | Báo "Sai email hoặc mật khẩu" | Đạt | |
| TC016 | Email không tồn tại | Nhập email chưa đăng ký | Báo cùng thông báo "Sai email hoặc mật khẩu" | Đạt | |
| TC017 | Đăng xuất | Bấm Đăng xuất khi đang đăng nhập | Về trạng thái chưa đăng nhập, mất chữ "Đăng xuất" | Đạt | |