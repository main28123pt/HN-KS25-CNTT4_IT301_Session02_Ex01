from don_hang import (
    add_order,
    count_by_district,
    find_order,
    format_order,  # [đã sửa] dùng hàm định dạng có sẵn để tiền ra dạng 460.000đ
    make_orders,
    money,
    total_cod,
)


def print_menu():
    print("\n=== QUẢN LÝ ĐƠN GIAO TRONG NGÀY GHTK ===")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")


def show_orders(orders):
    if not orders:  # [đã sửa] xử lý riêng khi danh sách đơn rỗng
        print("Danh sách đơn đang trống.")
        print("Tổng: 0 đơn, thu hộ 0đ.")
        return

    for idx, order in enumerate(orders, start=1):
        print(f"{idx}. {format_order(order)}")  # [đã sửa] in theo format_order để có dấu chấm phân cách tiền

    count, total_amount = total_cod(orders)
    print(f"Tổng: {count} đơn, thu hộ {money(total_amount)}.")  # [đã sửa] định dạng tổng tiền có dấu chấm


def add_order_menu(orders):
    code = input("Nhập mã đơn: ")
    receiver = input("Nhập tên người nhận: ")
    district = input("Nhập quận: ")
    cod_raw = input("Nhập tiền thu hộ (đồng): ")

    try:
        added = add_order(orders, code, receiver, district, cod_raw)
    except ValueError as err:  # [đã sửa] bắt ValueError để không crash chương trình và giữ nguyên danh sách
        print(f"Lỗi: {err}")
        return

    print(f"Đã thêm đơn {added[0]}. Hiện có {len(orders)} đơn.")


def find_order_menu(orders):
    code = input("Nhập mã đơn cần tra cứu: ")
    clean_code = code.strip().upper()  # [đã sửa] chuẩn hóa mã hiển thị khi không tìm thấy
    found, comparisons = find_order(orders, code)

    if found is not None:
        print(  # [đã sửa] dùng format_order(found) để đúng định dạng " | " và tiền có dấu chấm
            f"Tìm thấy: {format_order(found)} "
            f"(đã so sánh {comparisons} mã)."
        )
    else:
        print(f"Không tìm thấy đơn {clean_code} (đã so sánh {comparisons} mã).")


def district_menu(orders):
    district = input("Nhập tên quận: ")
    clean_district = district.strip()
    if not clean_district:  # [đã sửa] báo lỗi rõ ràng nếu nhập tên quận trống
        print("Lỗi: Quận không được để trống")
        return

    count = count_by_district(orders, clean_district)
    print(f"Quận {clean_district} có {count} đơn.")


def main():
    orders = make_orders()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()  # [đã sửa] strip để tránh lỗi khi gõ dư dấu cách

        if choice == "1":
            show_orders(orders)
        elif choice == "2":
            add_order_menu(orders)
        elif choice == "3":
            find_order_menu(orders)
        elif choice == "4":
            district_menu(orders)
        elif choice == "5":
            print("Đã lưu ca làm việc. Tạm biệt!")
            break
        else:  # [đã sửa] bẫy mọi lựa chọn không hợp lệ (chữ, số ngoài 1-5, số thập phân, rỗng)
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()