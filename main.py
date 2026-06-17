"""
============================================================
HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE
============================================================
- Áp dụng OOP: mỗi món đồ uống là một Object Drink
- Đóng gói dữ liệu: giá bán (__price) không được truy cập trực tiếp từ bên ngoài
- Mọi thao tác thực hiện thông qua Method của Class
============================================================
"""
# ============================================================
# LỚP DRINK - Đại diện cho một món đồ uống
# ============================================================
class Drink:
    """
    Lớp Drink đại diện cho một món đồ uống trong thực đơn của Rikkei Coffee.
    
    Thuộc tính:
        code (str):          Mã định danh món (vd: CF01)
        name (str):          Tên món (vd: Cà phê sữa)
        __price (int):       Giá bán (đóng gói - không truy cập trực tiếp từ ngoài)
        is_available (bool): Trạng thái kinh doanh (True: đang bán, False: ngừng bán)
    """

    def __init__(self, code: str, name: str, price: int):
        """
        Khởi tạo một món đồ uống mới.

        Tham số:
            code (str):  Mã món.
            name (str):  Tên món.
            price (int): Giá bán.

        Trạng thái mặc định: is_available = True (đang bán).
        """
        self.code = code              # Mã món - public
        self.name = name              # Tên món - public
        self.__price = price          # Giá bán - PRIVATE (đóng gói, bảo vệ dữ liệu)
        self.is_available = True      # Trạng thái kinh doanh - mặc định True

    # --------------------------------------------------------
    # PROPERTY - Getter cho giá bán
    # Cho phép ĐỌC giá bán nhưng KHÔNG cho phép SỬA trực tiếp
    # Lấy giá qua: obj.price (thay vì obj.__price)
    # --------------------------------------------------------
    @property
    def price(self) -> int:
        """
        Getter - Trả về giá bán của món.
        Dùng: drink.price  (thay vì drink.__price)
        """
        return self.__price

    # --------------------------------------------------------
    # INSTANCE METHOD - Chuyển đổi trạng thái kinh doanh
    # --------------------------------------------------------
    def toggle_available(self):
        """
        Chuyển đổi trạng thái kinh doanh của món:
        - Nếu đang bán (True)  -> chuyển thành ngừng bán (False)
        - Nếu ngừng bán (False) -> chuyển thành đang bán (True)
        """
        self.is_available = not self.is_available


# ============================================================
# KHỞI TẠO DỮ LIỆU MẪU
# Danh sách menu chứa các Object Drink, không phải Dictionary
# ============================================================
menu: list[Drink] = [
    Drink("CF01", "Cà phê sữa",     35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000),
]


# ============================================================
# CÁC HÀM CHỨC NĂNG (XỬ LÝ NGHIỆP VỤ)
# ============================================================

def display_drinks():
    """
    Chức năng 1: Hiển thị toàn bộ danh sách đồ uống dưới dạng bảng.
    - Giá bán được lấy qua @property (drink.price)
    - Trạng thái hiển thị: "Đang bán" hoặc "Ngừng bán"
    """
    print()
    print("--- DANH SÁCH ĐỒ UỐNG ---")
    print()
    # Tiêu đề bảng
    print(f"{'Mã món':<8} | {'Tên món':<20} | {'Giá bán':<10} | {'Trạng thái'}")
    print("-" * 65)

    for drink in menu:
        # Lấy giá qua @property (đóng gói), KHÔNG dùng drink.__price
        price_str = f"{drink.price:,}đ"  # Định dạng: 35,000đ
        status = "Đang bán" if drink.is_available else "Ngừng bán"
        print(f"{drink.code:<8} | {drink.name:<20} | {price_str:<10} | {status}")


def add_drink():
    """
    Chức năng 2: Thêm món đồ uống mới vào thực đơn.
    
    Luồng xử lý:
        1. Nhập mã món -> kiểm tra trùng
        2. Nhập tên món
        3. Nhập giá bán -> kiểm tra hợp lệ (> 0)
        4. Tạo Object Drink mới và thêm vào menu
    """
    print()
    # --- B1: Nhập mã món ---
    code = input("Nhập mã món: ").strip()

    # Kiểm tra mã món đã tồn tại chưa
    for drink in menu:
        if drink.code == code:
            print("Mã món đã tồn tại trong hệ thống!")
            return  # Thoát hàm, không thêm món

    # --- B2: Nhập tên món ---
    name = input("Nhập tên món: ").strip()

    # --- B3: Nhập giá bán và kiểm tra hợp lệ ---
    try:
        price = int(input("Nhập giá bán: ").strip())
    except ValueError:
        print("Giá bán không hợp lệ! (Phải là số nguyên)")
        return

    # Kiểm tra giá > 0
    if price <= 0:
        print("Giá bán không hợp lệ! (Phải lớn hơn 0)")
        return

    # --- B4: Tạo Object và thêm vào menu ---
    new_drink = Drink(code, name, price)
    menu.append(new_drink)
    print()
    print(f"Thành công: Đã thêm món {name} vào thực đơn!")


def toggle_drink_status():
    """
    Chức năng 3: Cập nhật trạng thái kinh doanh của món.
    
    Luồng xử lý:
        1. Nhập mã món cần cập nhật
        2. Tìm Object tương ứng trong menu
        3. Gọi Instance Method toggle_available() để đảo trạng thái
        4. Hiển thị trạng thái mới
    """
    print()
    code = input("Nhập mã món cần cập nhật: ").strip()

    # Tìm món theo mã
    for drink in menu:
        if drink.code == code:
            # Gọi Instance Method của Object để đảo trạng thái
            drink.toggle_available()

            # Hiển thị kết quả
            new_status = "Đang bán" if drink.is_available else "Ngừng bán"
            print()
            print(f"Đã cập nhật trạng thái món {code}.")
            print(f"Trạng thái hiện tại: {new_status}")
            return  # Tìm thấy và xử lý xong -> thoát

    # Không tìm thấy mã
    print("Không tìm thấy món có mã này!")


# ============================================================
# HÀM MAIN - Vòng lặp chính của chương trình
# ============================================================
def main():
    """
    Vòng lặp chính hiển thị Menu và xử lý lựa chọn của người dùng.
    Chạy liên tục cho đến khi người dùng chọn Thoát (4).
    """
    while True:
        # === In Menu chính ===
        print()
        print("=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===")
        print()
        print("1. Xem danh sách đồ uống")
        print("2. Thêm đồ uống mới")
        print("3. Cập nhật trạng thái kinh doanh")
        print("4. Thoát chương trình")
        print()
        print("=" * 46)

        # === Lấy lựa chọn từ người dùng ===
        choice = input("Chọn chức năng (1-4): ").strip()

        # === Điều hướng theo lựa chọn ===
        if choice == "1":
            display_drinks()

        elif choice == "2":
            add_drink()

        elif choice == "3":
            toggle_drink_status()

        elif choice == "4":
            print()
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
            break  # Thoát vòng lặp while

        else:
            print("Vui lòng chọn từ 1 đến 4!")


# ============================================================
# ENTRY POINT
# ============================================================
if __name__ == "__main__":
    main()
