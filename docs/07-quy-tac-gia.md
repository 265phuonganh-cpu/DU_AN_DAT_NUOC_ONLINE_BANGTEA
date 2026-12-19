# Quy tắc tính giá – Băng Tea

## 1. Công thức (dùng chung cho giao diện, server và test)
| Đại lượng | Công thức |
|---|---|
| Đơn giá 1 ly | base_price + phụ phí size + tổng giá topping |
| Phụ phí size | S: 0đ · M: +5.000đ · L: +10.000đ |
| Thành tiền | đơn giá × số lượng |
| Tạm tính | tổng các thành tiền |
| Giảm giá | min( floor(tạm tính × % / 100), max_discount ) |
| Phí ship | 0đ (cả giao tận nơi nội thành Huế và nhận tại quầy) |
| Tổng thanh toán | tạm tính − giảm giá |

## 2. Điều kiện mã giảm giá
Chỉ áp dụng khi tạm tính ≥ đơn tối thiểu của mã.
- WELCOME10: giảm 10%, tối đa 20.000đ, đơn từ 50.000đ
- GIAM15: giảm 15%, tối đa 15.000đ, đơn từ 80.000đ

## 3. Ví dụ 1 (mã WELCOME10)
Món 35.000đ + size M (5.000đ) + 2 topping (10.000đ) = 50.000đ mỗi ly
- Thành tiền = 50.000 × 2 = 100.000đ, nên tạm tính = 100.000đ
- Giảm = min(floor(100.000 × 10 / 100), 20.000) = min(10.000, 20.000) = **10.000đ**
- Tổng = 100.000 − 10.000 = **90.000đ**

## 4. Ví dụ 2 (chạm trần giảm giá, mã GIAM15)
Tạm tính 200.000đ
- Giảm = min(floor(200.000 × 15 / 100), 15.000) = min(30.000, 15.000) = **15.000đ**
- Tổng = 200.000 − 15.000 = **185.000đ**

## 5. Nguyên tắc
Giá luôn được tính lại ở server; giá do trình duyệt gửi lên không được tin.