SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    """Tạo bản sao danh sách đơn mẫu để tránh sửa trực tiếp hằng số gốc."""
    return [order[:] for order in SAMPLE_ORDERS]


def money(amount):  # [đã sửa] bổ sung hàm định dạng tiền có dấu chấm phân cách nghìn
    """1250000 -> "1.250.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def format_order(order):  # [đã sửa] bổ sung hàm định dạng dòng đơn theo mẫu
    """Một dòng mô tả đơn: "GH1001 | Nguyễn Văn An | Cầu Giấy | 350.000đ"."""
    return f"{order[0]} | {order[1]} | {order[2]} | {money(order[3])}"


def total_cod(orders):
    """Trả về (số lượng đơn, tổng tiền thu hộ)."""
    total_amount = sum(order[3] for order in orders)
    return len(orders), total_amount


def add_order(orders, code, receiver, district, cod):
    """Kiểm tra hợp lệ, chuẩn hóa mã đơn và thêm đơn mới vào cuối danh sách."""
    clean_code = str(code).strip().upper()  # [đã sửa] chuẩn hóa bỏ khoảng trắng 2 đầu và viết hoa
    if not clean_code:
        raise ValueError("Mã đơn không được để trống")

    for order in orders:
        if str(order[0]).strip().upper() == clean_code:  # [đã sửa] kiểm tra trùng không phân biệt hoa/thường
            raise ValueError(f"Mã đơn {clean_code} đã tồn tại")

    clean_receiver = str(receiver).strip()
    if not clean_receiver:
        raise ValueError("Người nhận không được để trống")

    clean_district = str(district).strip()
    if not clean_district:
        raise ValueError("Quận không được để trống")

    # [đã sửa] chặn bool vì trong Python isinstance(True, int) là True
    if isinstance(cod, bool):
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")

    # [đã sửa] chấp nhận cả int lẫn chuỗi số nguyên, loại bỏ số thực/chữ/số âm
    if isinstance(cod, int):
        cod_val = cod
    elif isinstance(cod, str):
        s = cod.strip()
        if not s.isdigit():
            raise ValueError("Tiền thu hộ phải là số nguyên không âm")
        cod_val = int(s)
    else:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")

    if cod_val < 0:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")

    new_order = [clean_code, clean_receiver, clean_district, cod_val]
    orders.append(new_order)
    return new_order


def find_order(orders, code):
    """Dò tuyến tính từ đầu danh sách, dừng ngay khi gặp. Trả về (order_or_none, comparisons)."""
    target = str(code).strip().upper()  # [đã sửa] chuẩn hóa mã tìm kiếm (bỏ space 2 đầu, không phân biệt hoa/thường)
    comparisons = 0
    for order in orders:
        comparisons += 1  # [đã sửa] đếm từng lần so sánh và dừng ngay khi khớp
        if str(order[0]).strip().upper() == target:
            return order, comparisons
    return None, comparisons


def count_by_district(orders, district):
    """Đếm số đơn theo tên quận, không phân biệt hoa thường."""
    clean_district = str(district).strip()
    if not clean_district:  # [đã sửa] kiểm tra quận rỗng/toàn khoảng trắng
        raise ValueError("Quận không được để trống")

    target = clean_district.lower()  # [đã sửa] so sánh không phân biệt hoa thường
    return sum(1 for order in orders if str(order[2]).strip().lower() == target)