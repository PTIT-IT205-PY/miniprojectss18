inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]

def main():
    while True:
        print("============= Quản Lý Kho Hàng - GROCERY STORE =============")
        print("1. Xem danh sách hàng tồn kho")
        print("2. Nhập thêm hàng hóa mới")
        print("3. Cập nhật số lượng tồn kho")
        print("4. Thoát chương trình")
        print("=============================================================")
        
        choice = input("Mời bạn chọn chức năng (1-4): ").strip()
        
        if choice == '1':
            show_inventory(inventory)
        elif choice == '2':
            add_item(inventory)

        elif choice == '4':
            print("\n🐸Chương trình đã kết thúc.")
            break
        else:
            print("👀 Tùy chọn không hợp lệ! Vui lòng chọn từ 1 đến 4.")

def show_inventory(inventory_list):
    print("\n" + "===============================================")
    print(f"{'DANH SÁCH HÀNG TỒN KHO':^45}")
    print("===============================================")
    
    if not inventory_list:
        print("Kho hàng hiện đang trống!")
        print("===============================================")
        return

    print(f"{'ID':<10}{'Tên hàng hóa':<25}{'Số lượng tồn':<10}")
    print("===============================================")
    
    for item in inventory_list:
        print(f"{item['id']:<10}{item['name']:<25}{item['quantity']:<10}")
    print("===============================================")

def add_item(inventory_list):
    print("\n--- NHẬP THÊM HÀNG HÓA MỚI ---")

    while True:
        item_id = input("Nhập mã hàng hóa (ID): ").strip()
        if not item_id:
            print("👀 Lỗi: Mã hàng hóa không được để trống! Vui lòng nhập lại.")
            continue

        id_exists = any(item['id'].lower() == item_id.lower() for item in inventory_list)
        if id_exists:
            print(f"👀 Lỗi: Mã ID '{item_id}' đã tồn tại trong kho! Vui lòng dùng chức năng cập nhật.")
            return
        break
if __name__ == "__main__":
    main()