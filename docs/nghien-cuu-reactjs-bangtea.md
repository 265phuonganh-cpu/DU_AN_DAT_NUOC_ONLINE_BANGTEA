# Báo cáo Nghiên cứu ReactJS – Dự án Đặt Nước Online Băng Tea (CNPMNHOM10-90)

## 1. Tổng quan về ReactJS
- **ReactJS** là thư viện JavaScript mã nguồn mở dùng để xây dựng giao diện người dùng (UI) theo hướng component tái sử dụng.
- Sử dụng **Virtual DOM** giúp cập nhật giao diện nhanh, mượt mà khi người dùng lọc menu, chọn size/topping hoặc cập nhật giỏ hàng theo thời gian thực.

## 2. Các khái niệm cốt lõi áp dụng cho Băng Tea
- **JSX & Component Architecture:** Chia nhỏ giao diện thành các thành phần độc lập như `Header`, `Banner`, `DrinkCard`, `DrinkDetailModal`, `CartDrawer`.
- **Props & State (`useState`, `useEffect`):**
  - `Props`: Truyền dữ liệu đồ uống (tên, giá, hình ảnh) từ danh sách menu xuống từng thẻ món.
  - `State`: Quản lý trạng thái chọn size (`S`, `M`, `L`), mức đường/đá, topping, số lượng và tính tổng tiền tự động.
- **Điều hướng (`React Router DOM`):** Chuyển trang mượt mà giữa Trang chủ (`/`), Menu (`/menu`), Chi tiết đồ uống (`/menu/:id`), Giỏ hàng (`/cart`) và Lịch sử đơn hàng (`/orders`).
- **Kết nối Backend API (`Axios` / `Fetch`):** Gọi API lấy danh sách đồ uống từ MySQL, gửi đơn hàng mới và tra cứu trạng thái đơn hàng.

## 3. Cấu trúc thư mục Frontend đề xuất
```text
frontend/
├── public/
│   └── images/              # Hình ảnh logo, banner, sản phẩm Băng Tea
└── src/
    ├── components/          # Header, Footer, DrinkCard, ToppingSelector
    ├── pages/               # HomePage, MenuPage, DrinkDetailPage, CartPage
    ├── services/            # api.js (kết nối Backend)
    ├── App.jsx              # Khai báo định tuyến React Router
    └── main.jsx             # Điểm khởi chạy ứng dụng