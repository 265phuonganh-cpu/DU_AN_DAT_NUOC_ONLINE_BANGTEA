MENU_CATEGORIES = ["Tất cả", "Trà sữa", "Trà trái cây", "Đá xay"]

DRINKS_MENU = [
    {
        "id": "TS01",
        "name": "Trà Sữa Trân Châu Đường Đen",
        "category": "Trà sữa",
        "base_price": 35000,
        "image": "tra-sua-tran-chau-duong-den.png",
        "description": "Sữa tươi thanh béo hòa quyện trân châu đường đen dẻo mềm nấu chậm.",
    },
    {
        "id": "TS02",
        "name": "Trà Oolong Kem Cheese",
        "category": "Trà sữa",
        "base_price": 38000,
        "image": "tra-oolong-kem-cheese.png",
        "description": "Trà Oolong rang thơm đậm vị phủ lớp kem phô mai mặn béo mịn màng.",
    },
    {
        "id": "TTC01",
        "name": "Trà Đào Cam Sả",
        "category": "Trà trái cây",
        "base_price": 32000,
        "image": "tra-dao-cam-sa.png",
        "description": "Hồng trà thanh mát kết hợp đào miếng giòn ngọt, cam vàng và hương sả.",
    },
    {
        "id": "TTC02",
        "name": "Trà Vải Hoa Hồng",
        "category": "Trà trái cây",
        "base_price": 34000,
        "image": "tra-vai-hoa-hong.png",
        "description": "Hương hoa hồng dịu nhẹ hòa cùng vải thiều mọng nước giải nhiệt.",
    },
    {
        "id": "DX01",
        "name": "Matcha Latte Đá Xay",
        "category": "Đá xay",
        "base_price": 40000,
        "image": "matcha-latte-da-xay.png",
        "description": "Bột matcha Nhật Bản xay mịn cùng sữa tươi và lớp kem tươi béo ngậy.",
    },
]


def render_menu(category="Tất cả", keyword=""):
    print("=" * 65)
    print("MENU ĐỒ UỐNG BĂNG TEA")
    print(f"Danh mục: {' | '.join(MENU_CATEGORIES)}")
    print(f"Bộ lọc hiện tại -> Danh mục: [{category}] | Từ khóa: '{keyword}'")
    print("=" * 65)

    filtered = [
        item
        for item in DRINKS_MENU
        if (category == "Tất cả" or item["category"].lower() == category.lower())
        and keyword.lower() in item["name"].lower()
    ]

    if not filtered:
        print("Không tìm thấy đồ uống phù hợp.")
        return

    for item in filtered:
        print(
            f"[{item['id']}] {item['name']} ({item['category']}) - "
            f"{item['base_price']:,} VNĐ | Ảnh: {item['image']}"
        )


if __name__ == "__main__":
    render_menu()