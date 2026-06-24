class InventoryItem:
    def __init__(self, id, name, category,
                 quantity, unit_price, storage_fee,
                 total_inventory_value, inventory_type):
        self.id = id
        self.name = name
        self.category = category
        self.quantity = quantity
        self.unit_price = unit_price
        self.storage_fee = storage_fee
        self.total_inventory_value = total_inventory_value
        self.inventory_type = inventory_type

    def calculate_inventory_value(self):
        self.total_inventory_value = (
            self.quantity * self.unit_price) + self.storage_fee
        return self.total_inventory_value

    def classify_inventory(self):
        if self.total_inventory_value > 50000000:
            self.inventory_type = "Rất cao"
        elif self.total_inventory_value > 20000000:
            self.inventory_type = "Cao"
        elif self.total_inventory_value > 5000000:
            self.inventory_type = "Trung bình"
        else:
            self.inventory_type = "Thấp"
        return self.inventory_type


class InventoryManager:
    def __init__(self):
        self.items = []

    def add_item(self):
        print("=== THÊM HÀNG HÓA MỚI ===")
        while True:
            id_input = get_universal_input("Nhập mã hàng hóa: ", type=str)
            is_duplicate = False

            for item in self.items:
                if item.id == id_input:
                    print(
                        f"Mã đơn hàng {id_input} đã tồn tại. Vui lòng nhập mã khác")
                    is_duplicate = True
            if is_duplicate == False:
                break

        name_input = get_universal_input("Nhập tên hàng hóa: ", type=str)
        category_input = get_universal_input(
            "Nhập danh mục hàng hóa: ", type=str)
        quantity_input = get_universal_input(
            "Nhập số lượng tồn kho: ", type=int, min_value=1, max_value=100000)
        unit_price_input = get_universal_input(
            "Nhập đơn giá nhập: ", type=int, min_value=1)
        storage_fee_input = get_universal_input(
            "Nhập chi phí lưu kho: ", type=int, min_value=1)

        new_item = InventoryItem(id_input, name_input,
                                 category_input, quantity_input,
                                 unit_price_input, storage_fee_input,
                                 0, "")

        new_item.calculate_inventory_value()
        new_item.classify_inventory()

        self.items.append(new_item)
        print(f"Đã thêm hàng hóa với id {id_input} thành công")

    def show_all(self):
        print("=== DANH SÁCH HÀNG HÓA ===")
        if len(self.items) == 0:
            print("Danh sách sản phẩm hiện tại đang trống")
            return

        print(f"{'ID':<4} | {'Tên hàng hóa':<4} | {'Danh mục':<4} | {'Số lượng tồn kho':<4} | {'Đơn giá nhập':<4} | {'Chi phí lưu kho':<4} | {'Tổng giá trị tồn kho':<4} | {'Phân loại tồn kho':<4}")
        print("-" * 128)
        for item in self.items:
            print(f"{item.id:<4} | {item.name:<12} | {item.category:<8} | {item.quantity:<16} | {item.unit_price:<12} | {item.storage_fee:<15} | {item.total_inventory_value:<20} | {item.inventory_type:<14}")
        print("-" * 128)

    def update_item(self):
        print("=== CẬP NHẬT HÀNG HÓA ===")
        id_input = get_universal_input(
            "Nhập mã hàng hóa cần cập nhật: ", type=str)

        found_item = None
        is_valid = False

        for item in self.items:
            if id_input == item.id:
                found_item = item
                is_valid = True
                break

        if is_valid == False:
            print(f"Không tìm thấy hàng hóa có mã {id_input} để cập nhật")
            return

        quantity_input = get_universal_input(
            "Nhập số lượng tồn kho: ", type=int, min_value=1, max_value=100000)
        unit_price_input = get_universal_input(
            "Nhập đơn giá nhập: ", type=int, min_value=1)
        storage_fee_input = get_universal_input(
            "Nhập chi phí lưu kho: ", type=int, min_value=1)

        found_item.quantity = quantity_input
        found_item.unit_price = unit_price_input
        found_item.storage_fee = storage_fee_input

        print(f"Đã cập nhật thành công cho hàng hóa có mã {id_input}")

    def delete_item(self):
        print("=== XÓA HÀNG HÓA ===")
        id_input = get_universal_input("Nhập mã hàng hóa cần XÓA: ", type=str)

        found_index = 0
        is_valid = False

        for i in range(len(self.items)):
            if id_input == self.items[i].id:
                found_index = i
                is_valid = True
                break

        if is_valid == False:
            print(f"Không tìm thấy hàng hóa có mã {id_input} để xóa")
            return

        while True:
            confirm_del = input(
                f"Bạn có chắc chắn muốn xóa hàng hóa có mã {id_input} (Y/N): ").upper()
            if confirm_del == "Y":
                del self.items[found_index]
                print(f"Đã xóa thành công hàng hóa có mã {id_input}")
                break
            elif confirm_del == "N":
                print(f"Đã hủy bỏ yêu cầu xóa hàng hóa có mã {id_input}")
                break
            else:
                print("Vui lòng chỉ nhập 'Y' hoặc 'N'")
                continue

    def search_item(self):
        print("=== TÌM KIẾM HÀNG HÓA ===")
        while True:
            choice = input("""1. Tìm kiếm theo TÊN hàng hóa
2. Tìm kiếm theo DANH MỤC hàng hóa
3. Thoát
=======================
>> Nhập lựa chọn của bạn (1-3): """)

            match choice:
                case "1":
                    name_input = get_universal_input(
                        "Nhập tên hàng hóa cần tìm: ", type=str)

                    found_item = []

                    for item in self.items:
                        if name_input in item.name:
                            found_item.append(item)

                    if len(found_item) == 0:
                        print(f"Không tìm thấy hàng hóa có tên {name_input}")
                        return
                    print("=== DANH SÁCH HÀNG HÓA CÓ TÊN TƯƠNG TỰ ===")
                    print(f"{'ID':<4} | {'Tên hàng hóa':<4} | {'Danh mục':<4} | {'Số lượng tồn kho':<4} | {'Đơn giá nhập':<4} | {'Chi phí lưu kho':<4} | {'Tổng giá trị tồn kho':<4} | {'Phân loại tồn kho':<4}")
                    print("-" * 128)
                    for item in found_item:
                        print(f"{item.id:<4} | {item.name:<12} | {item.category:<8} | {item.quantity:<16} | {item.unit_price:<12} | {item.storage_fee:<15} | {item.total_inventory_value:<20} | {item.inventory_type:<14}")
                    print("-" * 128)

                case "2":
                    category_input = get_universal_input(
                        "Nhập danh mục hàng hóa cần tìm: ", type=str)

                    found_item = []

                    for item in self.items:
                        if category_input in item.category:
                            found_item.append(item)

                    if len(found_item) == 0:
                        print(
                            f"Không tìm thấy hàng hóa có tên {category_input}")
                        return
                    print("=== DANH SÁCH HÀNG HÓA CÓ CÙNG DANH MỤC ===")
                    print(f"{'ID':<4} | {'Tên hàng hóa':<4} | {'Danh mục':<4} | {'Số lượng tồn kho':<4} | {'Đơn giá nhập':<4} | {'Chi phí lưu kho':<4} | {'Tổng giá trị tồn kho':<4} | {'Phân loại tồn kho':<4}")
                    print("-" * 128)
                    for item in found_item:
                        print(f"{item.id:<4} | {item.name:<12} | {item.category:<8} | {item.quantity:<16} | {item.unit_price:<12} | {item.storage_fee:<15} | {item.total_inventory_value:<20} | {item.inventory_type:<14}")
                    print("-" * 128)

                case "3":
                    print("Thoát tìm kiếm")
                    break
                case _:
                    print("Vui lòng nhập đúng chức năng trong MENU tìm kiếm")


def get_universal_input(prompt, type=str, min_value=None, max_value=None):
    while True:
        user_data = input(prompt).strip()
        if not user_data:
            print("Dữ liệu không được để trống")
            continue

        try:
            converted_type = type(user_data)
        except ValueError:
            if converted_type == int:
                print("Vui lòng nhập 1 số nguyên")
                continue
            elif converted_type == float:
                print("Vui lòng nhập 1 số thực")
                continue
            else:
                print("Không xác định được kiểu dữ liệu đầu vào")
                continue

        if converted_type in (float, int):
            if min_value is not None and min_value > converted_type:
                print(f"Vui lòng nhập số lớn hơn hoặc bằng {min_value}")
                continue
            if max_value is not None and max_value < converted_type:
                print(f"Vui lòng nhập số lớn hơn hoặc bằng {max_value}")
                continue

        return converted_type


def main():
    manager = InventoryManager()

    while True:
        choice = input("""============== MENU ==============
1. Hiển thị danh sách hàng hóa
2. Thêm hàng hóa mới
3. Cập nhật hàng hóa
4. Xóa hàng hóa
5. Tìm kiếm hàng hóa
6. Thoát
====================================
>> Nhập lựa chọn của bạn (1-6): """)

        match choice:
            case "1":
                manager.show_all()
            case "2":
                manager.add_item()
            case "3":
                manager.update_item()
            case "4":
                manager.delete_item()
            case "5":
                manager.search_item()
            case "6":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý kho hàng!")
                break
            case _:
                print("Vui lòng nhập đúng chức năng trong MENU")


if __name__ == "__main__":
    main()
