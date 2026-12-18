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

SIZE_OPTIONS = {
    "S": 0,
    "M": 5000,
    "L": 10000,
}

TOPPING_OPTIONS = {
    "Trân châu đường đen": 6000,
    "Kem cheese": 8000,
    "Thạch đào": 7000,
    "Pudding trứng": 7000,
}

SUGAR_LEVELS = ["0%", "30%", "50%", "70%", "100%"]
ICE_LEVELS = ["0%", "30%", "50%", "70%", "100%"]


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


def render_drink_detail(
    drink_id,
    size="M",
    sugar="70%",
    ice="70%",
    toppings=None,
    quantity=1,
):
    if toppings is None:
        toppings = []

    drink = next((item for item in DRINKS_MENU if item["id"] == drink_id), None)
    if not drink:
        print(f"\nKhông tìm thấy đồ uống có mã {drink_id}.")
        return

    size_extra = SIZE_OPTIONS.get(size, 0)
    topping_extra = sum(TOPPING_OPTIONS.get(t, 0) for t in toppings)
    unit_price = drink["base_price"] + size_extra + topping_extra
    total_price = unit_price * quantity

    topping_display = ", ".join(toppings) if toppings else "Không chọn topping"

    print("\n" + "=" * 65)
    print("CHI TIẾT ĐỒ UỐNG")
    print("=" * 65)
    print(f"Mã món: {drink['id']} | Tên: {drink['name']} | Danh mục: {drink['category']}")
    print(f"Hình ảnh: {drink['image']}")
    print(f"Mô tả: {drink['description']}")
    print(f"Giá gốc: {drink['base_price']:,} VNĐ")
    print(f"Size chọn: {size} (+{size_extra:,} VNĐ)")
    print(f"Mức đường: {sugar} | Mức đá: {ice}")
    print(f"Topping: {topping_display} (+{topping_extra:,} VNĐ)")
    print(f"Số lượng: {quantity} | Thành tiền: {total_price:,} VNĐ")
    print("=" * 65)


if __name__ == "__main__":
    render_menu()
    render_drink_detail(
        drink_id="TS01",
        size="L",
        sugar="50%",
        ice="70%",
        toppings=["Trân châu đường đen", "Kem cheese"],
        quantity=2,
    )