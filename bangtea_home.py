BRAND_NAME = "Băng Tea"
LOGO_TEXT = "[BĂNG TEA]"

NAV_ITEMS = [
    "Trang chủ",
    "Menu",
    "Sản phẩm nổi bật",
    "Giới thiệu",
    "Liên hệ",
]


def render_header():
    nav_display = " | ".join(NAV_ITEMS)
    print("=" * 60)
    print(f"{LOGO_TEXT} - {BRAND_NAME}")
    print(f"Điều hướng: {nav_display}")
    print("=" * 60)


def render_homepage_layout():
    render_header()
    print("[Khu vực 1: Banner giới thiệu thương hiệu]")
    print("[Khu vực 2: Danh sách sản phẩm đồ uống nổi bật]")
    print("[Khu vực 3: Giới thiệu và thông tin liên hệ cửa hàng]")


if __name__ == "__main__":
    render_homepage_layout()