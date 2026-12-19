# Bản đồ 55 task Jira – CNPMNHOM10

Mã task đầy đủ là `CNPMNHOM10-<ID>`. S = Sprint, SP = Story Point.

| S | ID | Tên task | Phụ trách | Ưu tiên | SP | Nhánh Git | Phụ thuộc |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 35 | Khảo sát & xác định yêu cầu | A (Phương Anh) | Highest | 2 | docs/CNPMNHOM10-35-khao-sat | – |
| 0 | 36 | Actor & Use Case chuẩn UML | B (Hà Anh) | Highest | 2 | docs/CNPMNHOM10-36-actor-use-case | 35 |
| 0 | 37 | Danh sách 14 User Story | A (Phương Anh) | Highest | 2 | docs/CNPMNHOM10-37-user-story | 35 |
| 0 | 38 | Priority & Story Point | B (Hà Anh) | High | 1 | docs/CNPMNHOM10-38-priority-story-point | 37 |
| 0 | 39 | Dọn GitHub Repo & tag legacy-v0 | A (Phương Anh) | Highest | 2 | chore/CNPMNHOM10-39-don-dep-repo | – |
| 0 | 60 | Thiết kế ERD 11 bảng & models.py | C (Linh) | Highest | 3 | feature/CNPMNHOM10-60-erd | 39, 63 |
| 0 | 61 | Nghiên cứu MySQL & ORM | C (Linh) | Medium | 2 | docs/CNPMNHOM10-61-nghien-cuu-mysql-orm | – |
| 0 | 62 | Clone repo & kiểm tra môi trường | C (Linh) | Highest | 1 | chore/CNPMNHOM10-62-clone-repo | 39 |
| 0 | 63 | Khung Skeleton FastAPI Sprint 0 | C (Linh) | Highest | 3 | feature/CNPMNHOM10-63-khung-skeleton | 39 |
| 0 | 64 | Kết nối CSDL, security & seed.py | C (Linh) | Highest | 2 | feature/CNPMNHOM10-64-ket-noi-csdl | 60, 63 |
| 0 | 88 | Thiết kế UI trang chủ & style.css | D (Quỳnh) | High | 3 | feature/CNPMNHOM10-88-ui-trang-chu | 63 |
| 0 | 89 | Thiết kế UI menu & chi tiết | D (Quỳnh) | High | 3 | feature/CNPMNHOM10-89-ui-menu | 88 |
| 0 | 90 | Nghiên cứu Jinja2 & Bootstrap 5 | D (Quỳnh) | Medium | 2 | docs/CNPMNHOM10-90-nghien-cuu-giao-dien | – |
| 0 | 91 | Thiết kế giỏ hàng, checkout, giá | E (Đan) | High | 2 | feature/CNPMNHOM10-91-thiet-ke-gio-hang | 35 |
| 0 | 92 | Test plan & hạ tầng pytest | E (Đan) | High | 2 | docs/CNPMNHOM10-92-nghien-cuu-kiem-thu | 63, 64 |
| 0 | 93 | Viết README & TASK_MAP.md | E (Đan) | High | 2 | docs/CNPMNHOM10-93-readme | 63 |
| 0 | 94 | Quy ước Branch & PR | E (Đan) | High | 1 | docs/CNPMNHOM10-94-git-branch | 39 |
| 1 | 40 | Đăng ký tài khoản (GET+POST) | B (Hà Anh) | Highest | 3 | feature/CNPMNHOM10-40-dang-ky | 63, 64 |
| 1 | 41 | Đăng nhập & POST logout | B (Hà Anh) | Highest | 2 | feature/CNPMNHOM10-41-dang-nhap | 40 |
| 1 | 42 | MENU sản phẩm (/, /menu) | C (Linh) | Highest | 3 | feature/CNPMNHOM10-42-menu-san-pham | 60, 64, 88 |
| 1 | 44 | Hoàn thiện chi tiết menu | D (Quỳnh) | High | 2 | feature/CNPMNHOM10-44-chi-tiet-menu | 42, 89 |
| 1 | 155 | Test đăng ký & đăng nhập (9 test) | E (Đan) | High | 2 | test/CNPMNHOM10-155-test-auth | 40, 41, 160 |
| 1 | 156 | Test hiển thị menu S1 (4 test) | D (Quỳnh) | High | 1 | test/CNPMNHOM10-156-test-menu | 42, 44 |
| 1 | 157 | Pricing service & unit test (5 test) | E (Đan) | High | 2 | test/CNPMNHOM10-157-unit-test-pricing | 63 |
| 1 | 159 | Review PR & biên bản Sprint 1 | A (Phương Anh) | High | 1 | docs/CNPMNHOM10-159-review-sprint1 | Sprint 1 |
| 1 | 160 | UI đăng ký & đăng nhập | D (Quỳnh) | Highest | 2 | feature/CNPMNHOM10-160-ui-auth-menu | 40, 41, 88 |
| 2 | 45 | Theo dõi S2 & API kiểm tra giỏ | A (Phương Anh) | High | 3 | feature/CNPMNHOM10-45-kiem-tra-gio-hang | 60, 157 |
| 2 | 46 | Xác thực & error handler giữ navbar | B (Hà Anh) | Highest | 2 | feature/CNPMNHOM10-46-xac-thuc-handler | 41, 42 |
| 2 | 47 | Tìm kiếm tiếng Việt, topping, size | C (Linh) | High | 2 | feature/CNPMNHOM10-47-tim-kiem-tieng-viet | 42 |
| 2 | 48 | Tinh chỉnh UI lọc & live price JS | D (Quỳnh) | High | 2 | feature/CNPMNHOM10-48-giao-dien-tuy-chinh | 47, 89 |
| 2 | 49 | Giỏ hàng (GET /cart) | E (Đan) | Highest | 3 | feature/CNPMNHOM10-49-gio-hang | 45, 46 |
| 2 | 95 | Thêm vào giỏ (cảnh báo trần 20) | E (Đan) | Highest | 2 | feature/CNPMNHOM10-95-them-vao-gio | 49 |
| 2 | 101 | Sửa/xóa giỏ hàng an toàn | E (Đan) | Highest | 2 | feature/CNPMNHOM10-101-sua-xoa-gio | 49 |
| 2 | 161 | Test giỏ hàng & tìm kiếm (13 test) | A (Phương Anh) | High | 2 | test/CNPMNHOM10-161-test-gio-hang | 45,47,95,101 |
| 3 | 50 | API tạo đơn (giữ note & PICKUP) | A (Phương Anh) | Highest | 4 | feature/CNPMNHOM10-50-tao-don-hang | 45, 51, 52 |
| 3 | 51 | Xác thực đặt hàng DELIVERY/PICKUP | B (Hà Anh) | Highest | 2 | feature/CNPMNHOM10-51-xac-thuc-dat-hang | 40 |
| 3 | 52 | Mã giảm giá & API validate | C (Linh) | Medium | 3 | feature/CNPMNHOM10-52-ma-giam-gia | 60 |
| 3 | 53 | UI xác nhận đơn hàng | D (Quỳnh) | High | 2 | feature/CNPMNHOM10-53-giao-dien-xac-nhan | 50 |
| 3 | 54 | Checkout (PICKUP toggle & bfcache) | E (Đan) | Highest | 3 | feature/CNPMNHOM10-54-checkout | 50, 52 |
| 3 | 108 | Order & địa chỉ (IDOR 404) | A (Phương Anh) | High | 2 | feature/CNPMNHOM10-108-order-dia-chi | 50 |
| 3 | 109 | Chọn phương thức thanh toán | B (Hà Anh) | High | 1 | feature/CNPMNHOM10-109-chon-thanh-toan | 54 |
| 3 | 162 | API thanh toán mô phỏng | C (Linh) | High | 2 | feature/CNPMNHOM10-162-api-thanh-toan | 50 |
| 3 | 163 | Test khuyến mãi & đặt đơn (20 test) | E (Đan) | High | 2 | test/CNPMNHOM10-163-test-dat-hang | 50,51,52,54,162 |
| 4 | 55 | Tích hợp, nghiệm thu, tag v1.0.0 | A (Phương Anh) | Highest | 2 | docs/CNPMNHOM10-55-nghiem-thu | Code S4 |
| 4 | 56 | API tài khoản & sổ địa chỉ | B (Hà Anh) | Medium | 2 | feature/CNPMNHOM10-56-tai-khoan-dia-chi | 46 |
| 4 | 57 | API ưu đãi & đánh giá (UQ DB) | C (Linh) | Low | 2 | feature/CNPMNHOM10-57-uu-dai-danh-gia | 60, 42 |
| 4 | 58 | UI trang ưu đãi & đánh giá | D (Quỳnh) | Low | 2 | feature/CNPMNHOM10-58-ui-uu-dai-danh-gia | 57 |
| 4 | 59 | Lịch sử đơn & test tracking (4 test) | B (Hà Anh) | Medium | 2 | feature/CNPMNHOM10-59-lich-su-don | 50 |
| 4 | 110 | Timeline & poll dừng COMPLETED | D (Quỳnh) | High | 2 | feature/CNPMNHOM10-110-theo-doi-don | 50 |
| 4 | 111 | UI lịch sử đặt hàng | B (Hà Anh) | Medium | 1 | feature/CNPMNHOM10-111-xem-lich-su | 59 |
| 4 | 112 | Tích hợp áp mã giảm giá | C (Linh) | Medium | 1 | feature/CNPMNHOM10-112-ap-ma-giam-gia | 52, 54 |
| 4 | 113 | UI chi tiết đơn (_summary.html) | D (Quỳnh) | Medium | 2 | feature/CNPMNHOM10-113-chi-tiet-don | 50 |
| 4 | 114 | UI sổ địa chỉ giao hàng | B (Hà Anh) | Medium | 2 | feature/CNPMNHOM10-114-luu-dia-chi | 56 |
| 4 | 164 | Sửa lỗi sau test & báo cáo đồ án | A (Phương Anh) | High | 2 | fix/CNPMNHOM10-164-sua-loi-bao-cao | 55 |
| 4 | 165 | Staff orders đủ topping/note (8 test) | A (Phương Anh) | High | 3 | feature/CNPMNHOM10-165-nhan-vien-trang-thai | 50, 46 |
