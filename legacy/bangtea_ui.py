from customers.auth import Auth
from bangtea_menu import DRINKS_MENU, MENU_CATEGORIES


def hien_thi_menu():
    print("\n=== DANH SÁCH MENU BẰNGTEA ===")
    for i, cat in enumerate(MENU_CATEGORIES, start=1):
        print(f"{i}. {cat}")

    chon = input("Chọn danh mục (nhập số, Enter để xem tất cả): ").strip()
    danh_muc = "Tất cả"
    if chon.isdigit() and 1 <= int(chon) <= len(MENU_CATEGORIES):
        danh_muc = MENU_CATEGORIES[int(chon) - 1]

    print(f"\n--- Món thuộc danh mục: {danh_muc} ---")
    for mon in DRINKS_MENU:
        if danh_muc == "Tất cả" or mon["category"] == danh_muc:
            print(f"[{mon['id']}] {mon['name']} - {mon['base_price']:,}đ ({mon['category']})")
            print(f"    Mô tả: {mon['description']}")


def main():
    auth = Auth()
    nguoi_dung_hien_tai = None

    while True:
        trang_thai = f"Xin chào, {nguoi_dung_hien_tai}" if nguoi_dung_hien_tai else "Chưa đăng nhập"
        print(f"\n================ BẰNGTEA ({trang_thai}) ================")
        print("1. Đăng ký tài khoản")
        print("2. Đăng nhập")
        print("3. Xem danh sách menu")
        print("0. Thoát")

        lua_chon = input("Nhập lựa chọn của bạn: ").strip()

        if lua_chon == "1":
            user = input("Nhập tên đăng nhập mới: ").strip()
            pwd = input("Nhập mật khẩu: ").strip()
            if auth.register(user, pwd):
                print("-> Đăng ký thành công! Bạn có thể đăng nhập ngay.")
            else:
                print("-> Đăng ký thất bại (tên đăng nhập trống hoặc đã tồn tại).")

        elif lua_chon == "2":
            user = input("Tên đăng nhập: ").strip()
            pwd = input("Mật khẩu: ").strip()
            if auth.login(user, pwd):
                nguoi_dung_hien_tai = user
                print(f"-> Đăng nhập thành công! Chào mừng {user}.")
            else:
                print("-> Sai tên đăng nhập hoặc mật khẩu.")

        elif lua_chon == "3":
            hien_thi_menu()

        elif lua_chon == "0":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại.")


if __name__ == "__main__":
    main()