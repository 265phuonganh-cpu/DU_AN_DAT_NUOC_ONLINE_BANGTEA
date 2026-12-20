# Nghiên cứu công nghệ giao diện: Jinja2 và Bootstrap 5

## 1. Mục đích và bối cảnh chọn công nghệ
- **Tên task gốc trên Jira:** Nghiên cứu ReactJS (`CNPMNHOM10-90`).
- **Công nghệ thực tế áp dụng:** **Jinja2 (Server-Side Rendering)** kết hợp **Bootstrap 5.3** và CSS tùy chỉnh cho giao diện Băng Tea.
- **Lý do chuyển đổi:** Dự án chạy theo kiến trúc monolith FastAPI nên Frontend và Backend nằm gọn trong thư mục `app/`, không cần cài đặt thêm Node.js, npm hay quy trình build phức tạp, giúp cả nhóm triển khai và chạy thử ngay bằng Python.

## 2. Các khái niệm cốt lõi của Jinja2
- **Kế thừa giao diện (`extends` / `block`):** Dùng `base.html` làm khung chung (navbar, footer, vùng hiển thị flash message), các trang con chỉ cần kế thừa và điền nội dung vào `{% block content %}` hoặc `{% block scripts %}`.
- **Tái sử dụng mảnh giao diện (`include`):** Tách các phần nhỏ lặp lại ở nhiều trang như thanh trạng thái (`_timeline.html`), tóm tắt đơn (`orders/_summary.html`), script tự động polling (`orders/_poll.html`).
- **Hàm giao diện (`macro`):** Gom các khối HTML có tham số vào `app/templates/_macros.html` để gọi lại ở nhiều nơi.
- **Bộ lọc định dạng (`filter`):** Dùng filter tự định nghĩa trong `app/templating.py` như `money` (định dạng tiền tệ `35.000đ`) và `dt` (định dạng ngày giờ Việt Nam `HH:MM dd/mm/yyyy`).

### Ví dụ cú pháp Jinja2 trích từ `app/templates/_macros.html`
```jinja2
{% macro tile(d, large=False) -%}
<div class="tile tile-{{ d.category_id % 4 }}{% if large %} tile-lg{% endif %}">
  {% if d.image_url %}<img src="{{ d.image_url }}" alt="{{ d.name }}">{% else %}🧋{% endif %}
</div>
{%- endmacro %}

{% macro drink_card(d) -%}
<a class="drink-card" href="/menu/{{ d.id }}">
  {{ tile(d) }}
  <div class="p-3 d-flex flex-column flex-grow-1">
    <div class="fw-medium">{{ d.name }}</div>
    <div class="muted small flex-grow-1">{{ d.category.name }}</div>
    <div class="price mt-2">{{ d.base_price | money }}</div>
  </div>
</a>
{%- endmacro %}

{% macro status_badge(status) -%}
<span class="badge-status st-{{ status }}">{{ STATUS_LABELS[status] }}</span>
{%- endmacro %}

{% macro fulfillment_badge(ft) -%}
<span class="badge {{ 'text-bg-info' if ft == 'PICKUP' else 'text-bg-light border' }}">
  {{ 'Nhận tại quầy' if ft == 'PICKUP' else 'Giao tận nơi' }}
</span>
{%- endmacro %}
