# DANH SÁCH USER STORY – BĂNGTEA

## 1. Giới thiệu

Tài liệu này mô tả 14 User Story của hệ thống website đặt nước trực tuyến BăngTea. Mỗi User Story được xây dựng theo mẫu:

**Là một [vai trò], tôi muốn [chức năng], để [lợi ích].**

Mỗi User Story có các tiêu chí chấp nhận (Acceptance Criteria – AC) cụ thể nhằm xác định điều kiện hoàn thành và hỗ trợ kiểm thử phần mềm.

## 2. Danh sách User Story và tiêu chí chấp nhận

### US01 – Đăng ký tài khoản

**User Story:**

Là một khách hàng, tôi muốn đăng ký tài khoản, để có thể sử dụng các chức năng đặt nước trực tuyến.

**Acceptance Criteria:**
- AC1: Hệ thống cho phép đăng ký khi nhập đầy đủ các thông tin bắt buộc và hợp lệ.
- AC2: Hệ thống thông báo lỗi khi thông tin không hợp lệ hoặc tài khoản đã tồn tại.
- AC3: Mật khẩu được mã hóa bằng bcrypt trước khi lưu vào cơ sở dữ liệu.

### US02 – Đăng nhập

**User Story:**

Là một khách hàng, tôi muốn đăng nhập tài khoản, để truy cập và sử dụng các chức năng cá nhân.

**Acceptance Criteria:**
- AC1: Đăng nhập thành công khi thông tin tài khoản và mật khẩu chính xác.
- AC2: Hệ thống thông báo lỗi khi tài khoản hoặc mật khẩu không chính xác.
- AC3: Người dùng chưa đăng nhập không được truy cập các chức năng yêu cầu xác thực.

### US03 – Xem menu và chi tiết đồ uống

**User Story:**

Là một khách hàng, tôi muốn xem menu và thông tin chi tiết đồ uống, để lựa chọn sản phẩm phù hợp.

**Acceptance Criteria:**
- AC1: Menu hiển thị danh sách đồ uống với tên, hình ảnh và giá bán.
- AC2: Khi chọn một sản phẩm, hệ thống hiển thị thông tin chi tiết của sản phẩm.
- AC3: Sản phẩm ngừng kinh doanh không được hiển thị như sản phẩm có thể đặt hàng.

### US04 – Tìm kiếm và lọc đồ uống

**User Story:**

Là một khách hàng, tôi muốn tìm kiếm và lọc đồ uống, để nhanh chóng tìm được sản phẩm mong muốn.

**Acceptance Criteria:**
- AC1: Hệ thống hiển thị các sản phẩm phù hợp với từ khóa tìm kiếm.
- AC2: Tìm kiếm tiếng Việt hỗ trợ cả từ khóa có dấu và không dấu.
- AC3: Hệ thống cho phép lọc sản phẩm theo các danh mục có sẵn.

### US05 – Chọn size và topping

**User Story:**

Là một khách hàng, tôi muốn lựa chọn size và topping, để tùy chỉnh đồ uống theo sở thích.

**Acceptance Criteria:**
- AC1: Hệ thống hiển thị các size và topping khả dụng của sản phẩm.
- AC2: Khi thay đổi size hoặc topping, giá sản phẩm được cập nhật tương ứng.
- AC3: Không cho phép chọn topping hoặc size không khả dụng.

### US06 – Quản lý giỏ hàng

**User Story:**

Là một khách hàng, tôi muốn thêm, sửa và xóa sản phẩm trong giỏ hàng, để quản lý các món trước khi đặt hàng.

**Acceptance Criteria:**
- AC1: Khách hàng có thể thêm sản phẩm vào giỏ hàng.
- AC2: Khách hàng có thể thay đổi số lượng hoặc xóa sản phẩm khỏi giỏ hàng.
- AC3: Tổng tiền giỏ hàng được cập nhật chính xác sau mỗi thay đổi.

### US07 – Đặt hàng

**User Story:**

Là một khách hàng, tôi muốn đặt đồ uống trực tuyến, để nhận được đơn hàng theo hình thức mong muốn.

**Acceptance Criteria:**
- AC1: Hệ thống cho phép kiểm tra sản phẩm, số lượng và tổng tiền trước khi xác nhận đặt hàng.
- AC2: Hệ thống lưu chính xác ghi chú của khách hàng khi tạo đơn hàng.
- AC3: Khách hàng được chọn PICKUP hoặc DELIVERY.
- AC4: PICKUP không bắt buộc nhập địa chỉ và phí vận chuyển bằng 0; DELIVERY bắt buộc nhập địa chỉ có ít nhất 10 ký tự và chỉ áp dụng miễn phí giao hàng trong nội thành Huế.

### US08 – Chọn phương thức thanh toán

**User Story:**

Là một khách hàng, tôi muốn lựa chọn phương thức thanh toán, để hoàn tất quá trình đặt hàng thuận tiện.

**Acceptance Criteria:**
- AC1: Hệ thống hiển thị các phương thức thanh toán được hỗ trợ.
- AC2: Hệ thống lưu phương thức thanh toán mà khách hàng đã chọn vào đơn hàng.
- AC3: Hệ thống thông báo kết quả thanh toán theo phương thức được triển khai.

### US09 – Áp dụng mã giảm giá

**User Story:**

Là một khách hàng, tôi muốn áp dụng mã giảm giá, để tiết kiệm chi phí khi đặt đồ uống.

**Acceptance Criteria:**
- AC1: Hệ thống kiểm tra tính hợp lệ của mã giảm giá khi khách hàng nhập mã.
- AC2: Mã hợp lệ được áp dụng và tổng tiền được cập nhật chính xác.
- AC3: Hệ thống thông báo khi mã giảm giá không hợp lệ hoặc không thể sử dụng.

### US10 – Theo dõi trạng thái đơn hàng

**User Story:**

Là một khách hàng, tôi muốn theo dõi trạng thái đơn hàng, để biết tiến trình xử lý đơn của mình.

**Acceptance Criteria:**
- AC1: Hệ thống hiển thị trạng thái hiện tại của đơn hàng.
- AC2: Trạng thái được cập nhật khi có thay đổi từ phía nhân viên.
- AC3: Hệ thống tự động dừng polling khi đơn hàng đạt trạng thái hoàn thành hoặc kết thúc.

### US11 – Xem lịch sử và chi tiết đơn hàng

**User Story:**

Là một khách hàng, tôi muốn xem lịch sử và chi tiết các đơn hàng, để kiểm tra lại những lần đặt nước trước đó.

**Acceptance Criteria:**
- AC1: Hệ thống hiển thị danh sách đơn hàng thuộc tài khoản khách hàng đang đăng nhập.
- AC2: Khách hàng có thể xem chi tiết từng đơn hàng gồm sản phẩm, số lượng, tổng tiền và trạng thái.
- AC3: Khách hàng không được xem thông tin đơn hàng của tài khoản khác.

### US12 – Quản lý thông tin và địa chỉ

**User Story:**

Là một khách hàng, tôi muốn quản lý thông tin cá nhân và địa chỉ, để thuận tiện khi đặt hàng.

**Acceptance Criteria:**
- AC1: Khách hàng có thể xem thông tin cá nhân và địa chỉ đã lưu.
- AC2: Khách hàng có thể cập nhật thông tin cá nhân và địa chỉ.
- AC3: Hệ thống kiểm tra dữ liệu hợp lệ trước khi lưu thay đổi.

### US13 – Đánh giá đồ uống

**User Story:**

Là một khách hàng, tôi muốn đánh giá đồ uống, để chia sẻ trải nghiệm và góp ý cho cửa hàng.

**Acceptance Criteria:**
- AC1: Hệ thống cho phép khách hàng gửi đánh giá theo hình thức được hỗ trợ.
- AC2: Hệ thống lưu đánh giá gắn với sản phẩm và tài khoản khách hàng.
- AC3: Hệ thống thông báo kết quả khi gửi đánh giá thành công hoặc thất bại.

### US14 – Nhân viên cập nhật trạng thái đơn hàng

**User Story:**

Là một nhân viên, tôi muốn xem thông tin và cập nhật trạng thái đơn hàng, để xử lý đơn hàng chính xác và kịp thời.

**Acceptance Criteria:**
- AC1: Nhân viên có thể xem danh sách đơn hàng cần xử lý.
- AC2: Chi tiết đơn hàng hiển thị đầy đủ sản phẩm, size, topping và ghi chú của khách hàng.
- AC3: Nhân viên có thể cập nhật trạng thái đơn hàng theo quy trình được hỗ trợ.
- AC4: Trạng thái mới được lưu và hiển thị cho khách hàng theo dõi.

## 3. Tổng kết

Hệ thống BăngTea gồm 14 User Story, bao quát các chức năng dành cho khách hàng và nhân viên.

Các User Story được xây dựng theo mẫu thống nhất và có tiêu chí chấp nhận cụ thể, hỗ trợ quá trình phát triển, kiểm thử và nghiệm thu phần mềm.

## 4. Ràng buộc và ghi chú

- Hệ thống triển khai dưới dạng website.
- Backend: Python + FastAPI.
- Frontend: ReactJS + Vite.
- Database: MySQL 8.
- Thời gian hệ thống sử dụng múi giờ Việt Nam UTC+7.
- Hình thức nhận hàng gồm PICKUP và DELIVERY theo Task 35.
- Thanh toán thực hiện theo phạm vi mô phỏng đã thống nhất.
- Các chi tiết nghiệp vụ chưa được xác nhận phải đối chiếu với tài liệu khảo sát trước khi triển khai.