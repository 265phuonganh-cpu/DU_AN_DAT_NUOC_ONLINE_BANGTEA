BRAND_NAME = "Băng Tea"
LOGO_TEXT = "[BĂNG TEA]"

NAV_ITEMS = [
    "Trang chủ",
    "Menu",
    "Sản phẩm nổi bật",
    "Giới thiệu",
    "Liên hệ",
]

BANNER_INFO = {
    "image": "banner-bangtea.png",
    "title": "Đậm Vị Trà Tươi - Mát Lành Từng Ngụm",
    "description": (
        "Băng Tea mang đến các món trà sữa, trà trái cây và đồ uống mát lạnh "
        "pha chế mỗi ngày, dễ dàng đặt online nhanh chóng."
    ),
    "slogan": "Tươi ngon mỗi ngày cùng Băng Tea",
}

FEATURED_PRODUCTS = [
    {
        "name": "Trà Sữa Trân Châu Đường Đen",
        "price": 35000,
        "image": "tra-sua-tran-chau-duong-den.png",
    },
    {
        "name": "Trà Đào Cam Sả",
        "price": 32000,
        "image": "tra-dao-cam-sa.png",
    },
    {
        "name": "Trà Oolong Kem Cheese",
        "price": 38000,
        "image": "tra-oolong-kem-cheese.png",
    },
    {
        "name": "Matcha Latte Đá Xay",
        "price": 40000,
        "image": "matcha-latte-da-xay.png",
    },
]

STORE_INFO = {
    "about": (
        "Băng Tea chuyên phục vụ trà sữa và trà trái cây tươi với nguyên liệu "
        "chọn lọc, công thức thanh vị và dịch vụ giao hàng tận nơi."
    ),
    "address": "123 Đường Nguyễn Huệ, TP. Huế",
    "phone": "0905 123 456",
    "email": "lienhe@bangtea.vn",
    "open_hours": "07:30 - 22:00 (Hằng ngày)",
}


def render_header():
    nav_display = " | ".join(NAV_ITEMS)
    print("=" * 60)
    print(f"{LOGO_TEXT} - {BRAND_NAME}")
    print(f"Điều hướng: {nav_display}")
    print("=" * 60)


def render_banner():
    print("\n--- BANNER GIỚI THIỆU THƯƠNG HIỆU ---")
    print(f"Hình ảnh: {BANNER_INFO['image']}")
    print(f"Tiêu đề: {BANNER_INFO['title']}")
    print(f"Giới thiệu: {BANNER_INFO['description']}")
    print(f"Thông điệp: {BANNER_INFO['slogan']}")


def render_featured_products():
    print("\n--- SẢN PHẨM ĐỒ UỐNG NỔI BẬT ---")
    for idx, product in enumerate(FEATURED_PRODUCTS, start=1):
        print(
            f"{idx}. {product['name']} | Giá: {product['price']:,} VNĐ | "
            f"Ảnh: {product['image']}"
        )


def render_store_info():
    print("\n--- GIỚI THIỆU & THÔNG TIN LIÊN HỆ CỬA HÀNG ---")
    print(f"Về chúng tôi: {STORE_INFO['about']}")
    print(f"Địa chỉ: {STORE_INFO['address']}")
    print(f"Hotline: {STORE_INFO['phone']}")
    print(f"Email: {STORE_INFO['email']}")
    print(f"Giờ mở cửa: {STORE_INFO['open_hours']}")
    print("=" * 60)


def render_homepage():
    render_header()
    render_banner()
    render_featured_products()
    render_store_info()


if __name__ == "__main__":
    render_homepage()