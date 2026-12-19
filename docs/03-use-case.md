# 03 – Mô tả Use Case hệ thống Băng Tea

## 1. Tổng quan

Hệ thống website Băng Tea có hai tác nhân chính:

- **Khách hàng:** Đăng ký, đăng nhập, xem menu, tìm kiếm đồ uống, tùy chỉnh đồ uống, quản lý giỏ hàng, đặt hàng, thanh toán và quản lý thông tin đơn hàng.
- **Nhân viên:** Đăng nhập và cập nhật trạng thái đơn hàng.

## 2. Danh sách Use Case

| Mã | Tên Use Case | Actor |
|---|---|---|
| UC01 | Đăng ký | Khách hàng |
| UC02 | Đăng nhập | Khách hàng, Nhân viên |
| UC03 | Xem menu | Khách hàng |
| UC04 | Tìm kiếm, lọc | Khách hàng |
| UC05 | Tùy chỉnh đồ uống (size, topping) | Khách hàng |
| UC06 | Quản lý giỏ hàng | Khách hàng |
| UC07 | Đặt hàng | Khách hàng |
| UC08 | Chọn phương thức thanh toán | Khách hàng |
| UC09 | Áp mã giảm giá | Khách hàng |
| UC10 | Theo dõi đơn | Khách hàng |
| UC11 | Xem lịch sử đơn | Khách hàng |
| UC12 | Quản lý địa chỉ | Khách hàng |
| UC13 | Đánh giá đồ uống | Khách hàng |
| UC14 | Cập nhật trạng thái đơn | Nhân viên |

## 3. Mô tả chi tiết Use Case

### UC01 – Đăng ký

- **Actor:** Khách hàng.
- **Tiền điều kiện:** Khách hàng chưa đăng nhập.
- **Luồng chính:**
  1. Khách hàng chọn chức năng Đăng ký.
  2. Hệ thống hiển thị biểu mẫu đăng ký.
  3. Khách hàng nhập họ tên, email, số điện thoại và mật khẩu.
  4. Hệ thống kiểm tra thông tin.
  5. Hệ thống tạo tài khoản và thông báo đăng ký thành công.
- **Luồng thay thế:** Email đã tồn tại hoặc thông tin không hợp lệ, hệ thống hiển thị lỗi và yêu cầu nhập lại.
- **Hậu điều kiện:** Tài khoản khách hàng được tạo.

### UC02 – Đăng nhập

- **Actor:** Khách hàng, Nhân viên.
- **Tiền điều kiện:** Người dùng đã có tài khoản.
- **Luồng chính:**
  1. Người dùng chọn Đăng nhập.
  2. Hệ thống hiển thị biểu mẫu đăng nhập.
  3. Người dùng nhập email và mật khẩu.
  4. Hệ thống kiểm tra thông tin.
  5. Hệ thống tạo phiên đăng nhập và chuyển đến trang phù hợp.
- **Luồng thay thế:** Email hoặc mật khẩu không chính xác, hệ thống thông báo đăng nhập thất bại.
- **Hậu điều kiện:** Người dùng đăng nhập thành công.

### UC03 – Xem menu

- **Actor:** Khách hàng.
- **Tiền điều kiện:** Website đang hoạt động.
- **Luồng chính:**
  1. Khách hàng truy cập trang menu.
  2. Hệ thống hiển thị danh sách đồ uống.
  3. Khách hàng xem tên, hình ảnh, giá và thông tin sản phẩm.
- **Luồng thay thế:** Không có sản phẩm phù hợp, hệ thống hiển thị thông báo danh sách trống.
- **Hậu điều kiện:** Khách hàng xem được menu.

### UC04 – Tìm kiếm, lọc

- **Actor:** Khách hàng.
- **Tiền điều kiện:** Khách hàng đang xem menu.
- **Luồng chính:**
  1. Khách hàng nhập từ khóa hoặc chọn bộ lọc.
  2. Hệ thống tiếp nhận yêu cầu.
  3. Hệ thống hiển thị danh sách đồ uống phù hợp.
- **Luồng thay thế:** Không tìm thấy sản phẩm phù hợp, hệ thống thông báo không có kết quả.
- **Hậu điều kiện:** Danh sách sản phẩm được lọc theo yêu cầu.

### UC05 – Tùy chỉnh đồ uống (size, topping)

- **Actor:** Khách hàng.
- **Tiền điều kiện:** Khách hàng đang xem một sản phẩm.
- **Luồng chính:**
  1. Khách hàng chọn đồ uống.
  2. Hệ thống hiển thị các tùy chọn size và topping.
  3. Khách hàng chọn size, topping và số lượng.
  4. Hệ thống cập nhật thông tin và giá của đồ uống.
- **Luồng thay thế:** Tùy chọn không còn khả dụng, hệ thống thông báo và yêu cầu chọn lại.
- **Hậu điều kiện:** Thông tin tùy chỉnh được xác định.

### UC06 – Quản lý giỏ hàng

- **Actor:** Khách hàng.
- **Tiền điều kiện:** Khách hàng đã chọn ít nhất một sản phẩm.
- **Luồng chính:**
  1. Khách hàng mở giỏ hàng.
  2. Hệ thống hiển thị các sản phẩm trong giỏ.
  3. Khách hàng có thể thay đổi số lượng hoặc xóa sản phẩm.
  4. Hệ thống tính lại tổng tiền.
- **Luồng thay thế:** Giỏ hàng chưa có sản phẩm, hệ thống hiển thị thông báo giỏ hàng trống.
- **Hậu điều kiện:** Giỏ hàng được cập nhật.

### UC07 – Đặt hàng

- **Actor:** Khách hàng.
- **Tiền điều kiện:** Đã đăng nhập; giỏ hàng có ít nhất một món còn bán.
- **Luồng chính:**
  1. Khách bấm Thanh toán ở giỏ hàng.
  2. Hệ thống hiển thị form nhận hàng và các phương thức thanh toán.
  3. Khách nhập thông tin, có thể nhập mã giảm giá, bấm Đặt hàng.
  4. Hệ thống kiểm tra dữ liệu, tạo đơn, làm trống giỏ và hiển thị trang xác nhận.
- **Luồng thay thế:**
  - Dữ liệu sai (số điện thoại, địa chỉ): hiện lỗi, giữ nguyên giỏ hàng.
  - Mã giảm giá hết hạn hoặc chưa đủ giá trị tối thiểu: hiện lý do, không tạo đơn.
- **Hậu điều kiện:** Đơn có trạng thái Chờ xác nhận; giỏ hàng trống.

### UC08 – Chọn phương thức thanh toán

- **Actor:** Khách hàng.
- **Tiền điều kiện:** Khách hàng đang thực hiện đặt hàng.
- **Luồng chính:**
  1. Hệ thống hiển thị các phương thức thanh toán.
  2. Khách hàng chọn phương thức mong muốn.
  3. Hệ thống ghi nhận phương thức thanh toán.
- **Luồng thay thế:** Phương thức không hợp lệ hoặc không khả dụng, hệ thống yêu cầu chọn lại.
- **Hậu điều kiện:** Phương thức thanh toán được xác định cho đơn hàng.

### UC09 – Áp mã giảm giá

- **Actor:** Khách hàng.
- **Tiền điều kiện:** Khách hàng đang đặt hàng và có mã giảm giá.
- **Luồng chính:**
  1. Khách hàng nhập mã giảm giá.
  2. Hệ thống kiểm tra mã.
  3. Hệ thống áp dụng mức giảm nếu mã hợp lệ.
  4. Hệ thống cập nhật tổng tiền.
- **Luồng thay thế:** Mã hết hạn, không hợp lệ hoặc không đạt giá trị tối thiểu, hệ thống hiển thị lý do.
- **Hậu điều kiện:** Tổng tiền được cập nhật theo mã giảm giá hợp lệ.

### UC10 – Theo dõi đơn

- **Actor:** Khách hàng.
- **Tiền điều kiện:** Khách hàng đã đăng nhập và có đơn hàng.
- **Luồng chính:**
  1. Khách hàng mở chức năng theo dõi đơn.
  2. Hệ thống hiển thị thông tin và trạng thái đơn hàng.
  3. Khách hàng xem trạng thái hiện tại của đơn.
- **Luồng thay thế:** Không có đơn hàng, hệ thống thông báo chưa có đơn.
- **Hậu điều kiện:** Khách hàng xem được trạng thái đơn hàng.

### UC11 – Xem lịch sử đơn

- **Actor:** Khách hàng.
- **Tiền điều kiện:** Khách hàng đã đăng nhập.
- **Luồng chính:**
  1. Khách hàng chọn Lịch sử đơn hàng.
  2. Hệ thống truy xuất các đơn thuộc khách hàng.
  3. Hệ thống hiển thị danh sách đơn hàng theo thứ tự mới nhất trước.
- **Luồng thay thế:** Chưa có đơn hàng, hệ thống hiển thị thông báo chưa có đơn.
- **Hậu điều kiện:** Khách hàng xem được lịch sử đơn hàng của mình.

### UC12 – Quản lý địa chỉ

- **Actor:** Khách hàng.
- **Tiền điều kiện:** Khách hàng đã đăng nhập.
- **Luồng chính:**
  1. Khách hàng mở sổ địa chỉ.
  2. Hệ thống hiển thị các địa chỉ đã lưu.
  3. Khách hàng thêm, sửa, xóa hoặc chọn địa chỉ mặc định.
  4. Hệ thống cập nhật thông tin địa chỉ.
- **Luồng thay thế:** Thông tin địa chỉ không hợp lệ, hệ thống hiển thị lỗi.
- **Hậu điều kiện:** Danh sách địa chỉ được cập nhật.

### UC13 – Đánh giá đồ uống

- **Actor:** Khách hàng.
- **Tiền điều kiện:** Khách hàng đã đăng nhập và đáp ứng điều kiện đánh giá sản phẩm.
- **Luồng chính:**
  1. Khách hàng mở sản phẩm cần đánh giá.
  2. Khách hàng nhập nội dung và mức đánh giá.
  3. Hệ thống kiểm tra thông tin.
  4. Hệ thống lưu đánh giá.
- **Luồng thay thế:** Nội dung hoặc mức đánh giá không hợp lệ, hệ thống hiển thị lỗi.
- **Hậu điều kiện:** Đánh giá được lưu nếu hợp lệ.

### UC14 – Cập nhật trạng thái đơn

- **Actor:** Nhân viên.
- **Tiền điều kiện:** Nhân viên đã đăng nhập và có quyền quản lý đơn hàng.
- **Luồng chính:**
  1. Nhân viên mở danh sách đơn hàng.
  2. Hệ thống hiển thị các đơn cần xử lý.
  3. Nhân viên chọn đơn hàng và trạng thái mới.
  4. Hệ thống kiểm tra quyền và cập nhật trạng thái.
  5. Hệ thống thông báo cập nhật thành công.
- **Luồng thay thế:** Nhân viên không có quyền hoặc trạng thái không hợp lệ, hệ thống từ chối cập nhật và thông báo lỗi.
- **Hậu điều kiện:** Trạng thái đơn hàng được cập nhật.

## 4. Các quan hệ giữa Use Case

- UC07 Đặt hàng `include` UC08 Chọn phương thức thanh toán.
- UC04 Tìm kiếm, lọc `extend` UC03 Xem menu.
- UC09 Áp mã giảm giá `extend` UC07 Đặt hàng.
- Các chức năng cần tài khoản sử dụng quan hệ `include` với UC02 Đăng nhập.

## 5. Sơ đồ Use Case

Sơ đồ Use Case được lưu tại: `docs/usecase.png`.