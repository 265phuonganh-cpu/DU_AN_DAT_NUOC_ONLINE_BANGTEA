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


def render_homepage_layout():
    render_header()
    render_banner()
    print("\n[Khu vực 2: Danh sách sản phẩm đồ uống nổi bật]")
    print("[Khu vực 3: Giới thiệu và thông tin liên hệ cửa hàng]")


if __name__ == "__main__":
    render_homepage_layout()