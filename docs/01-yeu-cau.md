# 1. Mô tả hệ thống

BăngTea là hệ thống website đặt nước trực tuyến dành cho khách hàng của tiệm trà sữa BăngTea. Hệ thống cho phép khách hàng xem menu, lựa chọn đồ uống, tùy chỉnh size, topping, ghi chú lượng đường và đá, đặt hàng, thanh toán mô phỏng và theo dõi trạng thái đơn hàng.

Hệ thống hỗ trợ hai hình thức nhận hàng:
- PICKUP: Khách hàng đặt hàng và đến trực tiếp cửa hàng nhận nước, không tính phí vận chuyển và không bắt buộc nhập địa chỉ.
- DELIVERY: Khách hàng đặt hàng và được giao tận nơi miễn phí trong nội thành Huế. Khách hàng bắt buộc nhập địa chỉ giao hàng có ít nhất 10 ký tự.

# 2. Tác nhân

## 2.1. Khách hàng
- Đăng ký và đăng nhập tài khoản.
- Xem danh sách đồ uống và thông tin sản phẩm.
- Lựa chọn size, topping và tùy chỉnh đường, đá.
- Thêm sản phẩm vào giỏ hàng.
- Đặt hàng và lựa chọn hình thức nhận hàng.
- Thanh toán mô phỏng.
- Theo dõi trạng thái đơn hàng.
- Xem lịch sử đơn hàng.
- Sử dụng mã giảm giá và đánh giá đơn hàng (theo kết quả khảo sát).

## 2.2. Nhân viên
- Đăng nhập hệ thống.
- Xem danh sách đơn hàng.
- Tiếp nhận và xử lý đơn hàng.
- Cập nhật trạng thái đơn hàng.
- Kiểm tra thông tin nhận hàng và giao hàng.

# 3. Các nhóm chức năng

## 3.1. Quản lý tài khoản
- Đăng ký tài khoản.
- Đăng nhập và đăng xuất.
- Quản lý thông tin cá nhân.

## 3.2. Quản lý menu
- Hiển thị danh sách đồ uống.
- Xem chi tiết sản phẩm.
- Lựa chọn size và topping.
- Tùy chỉnh lượng đường và đá.

## 3.3. Quản lý giỏ hàng và đặt hàng
- Thêm, sửa, xóa sản phẩm trong giỏ.
- Kiểm tra thông tin đơn hàng.
- Lựa chọn PICKUP hoặc DELIVERY.
- Nhập địa chỉ khi chọn DELIVERY.
- Áp dụng mã giảm giá nếu được hỗ trợ.

## 3.4. Thanh toán
- Hiển thị tổng tiền đơn hàng.
- Hỗ trợ thanh toán mô phỏng.
- Lưu thông tin thanh toán của đơn hàng.

## 3.5. Quản lý đơn hàng
- Khách hàng theo dõi trạng thái đơn hàng.
- Khách hàng xem lịch sử đặt hàng.
- Nhân viên tiếp nhận và cập nhật trạng thái đơn hàng.

# 4. Yêu cầu phi chức năng

- Giao diện responsive, tương thích với máy tính và thiết bị di động.
- Mật khẩu người dùng phải được mã hóa bằng bcrypt trước khi lưu vào cơ sở dữ liệu.
- Kiểm tra dữ liệu ở phía máy chủ (server-side validation).
- Thời gian hệ thống sử dụng múi giờ Việt Nam UTC+7.
- Giao diện dễ sử dụng, rõ ràng và thân thiện.
- Bảo vệ thông tin tài khoản và dữ liệu người dùng.

# 5. Ràng buộc hệ thống

- Hệ thống triển khai dưới dạng website.
- Backend sử dụng Python và FastAPI.
- Frontend sử dụng ReactJS và Vite.
- Cơ sở dữ liệu sử dụng MySQL 8.
- Chỉ triển khai một chi nhánh BăngTea.
- Thanh toán chỉ thực hiện ở mức mô phỏng, không tích hợp cổng thanh toán thực tế.
- PICKUP: Không bắt buộc nhập địa chỉ giao hàng, phí vận chuyển bằng 0.
- DELIVERY: Bắt buộc nhập địa chỉ có ít nhất 10 ký tự, miễn phí giao hàng trong nội thành Huế.
- Các yêu cầu về mã giảm giá, đánh giá và nghiệp vụ khác thực hiện theo kết quả khảo sát được nhóm thống nhất.