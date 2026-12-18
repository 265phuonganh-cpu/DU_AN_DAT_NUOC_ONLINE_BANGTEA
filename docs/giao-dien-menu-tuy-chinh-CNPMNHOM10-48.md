# Đặc tả & Bản phác thảo giao diện Menu & Tùy chỉnh (`CNPMNHOM10-48`)

## 1. Liên kết Jira
- Task cha: `CNPMNHOM10-48` — Giao diện menu, tùy chỉnh
- Subtasks liên quan:
  - `CNPMNHOM10-75`: Thiết kế giao diện menu đồ uống (2h)
  - `CNPMNHOM10-76`: Xây dựng chức năng hiển thị và lựa chọn đồ uống (2h)
  - `CNPMNHOM10-77`: Xây dựng giao diện tùy chỉnh đồ uống (2h)
  - `CNPMNHOM10-78`: Kết nối API sản phẩm với ReactJS (3h)
  - `CNPMNHOM10-79`: Viết Unit Test cho chức năng tìm kiếm, lọc và tùy chỉnh sản phẩm (2h)

## 2. Dữ liệu & Tùy chọn đối chiếu từ `bangtea_menu.py`
- Thương hiệu: Băng Tea
- Danh mục: `Tất cả`, `Trà sữa`, `Trà trái cây`, `Đá xay`
- Size: `S` (+0 VNĐ), `M` (+5.000 VNĐ), `L` (+10.000 VNĐ)
- Topping: `Trân châu đường đen` (+6.000 VNĐ), `Kem cheese` (+8.000 VNĐ), `Thạch đào` (+7.000 VNĐ), `Pudding trứng` (+7.000 VNĐ)
- Mức đường / Mức đá: `0%`, `30%`, `50%`, `70%`, `100%`

## 3. Cấu trúc component ReactJS đề xuất cho Băng Tea
- `MenuPage`: quản lý state danh mục, từ khóa tìm kiếm, món đang chọn và gọi API/dữ liệu sản phẩm.
- `CategoryFilter`: lọc đồ uống theo danh mục và ô tìm kiếm.
- `DrinkCard` & `DrinkList`: hiển thị hình ảnh, tên, danh mục, giá gốc và xử lý chọn món.
- `DrinkCustomizer`: chọn size, mức đường, mức đá, topping, số lượng và tính thành tiền.
