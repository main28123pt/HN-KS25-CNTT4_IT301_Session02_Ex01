# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Bẫy / trường hợp đặc biệt |
|---|---|---|---|
| 1 | không nhập | in từng đơn có stt + `Tổng: <số đơn> đơn, thu hộ <tổng tiền>đ.` | ds rỗng: in `Danh sách đơn đang trống.` và tổng `0 đơn, thu hộ 0đ.` |
| 2 | mã đơn, người nhận, quận (`string`); tiền thu hộ (`int >= 0`, nhập từ chuỗi) | chuẩn hóa mã (bỏ khoảng trống 2 đầu, viết hoa), thêm vào cuối ds, in `Đã thêm đơn <mã>. Hiện có <n> đơn.` | `add_order` raise `ValueError` đúng docstring, giữ nguyên ds, `main.py` in `Lỗi: <thông báo>` (mã trống/trùng kể cả `gh1001`, tên trống, quận trống, tiền âm/`12.5`/`abc`) |
| 3 | mã đơn (`string`) | chuẩn hóa mã (bỏ khoảng trống 2 đầu, không phân biệt hoa thường), tìm từ đầu dừng ngay khi thấy, in `Tìm thấy: ... (đã so sánh <k> mã).` | gõ kiểu `"  gh1003 "` vẫn tìm ra; không có thì in `Không tìm thấy đơn <mã> (đã so sánh <n> mã).` |
| 4 | tên quận (`string`) | đếm không phân biệt hoa thường, in `Quận <tên> có <k> đơn.` | quận trống in `Lỗi: Quận không được để trống`; không có đơn thì ra `0` đơn |
| Menu | lựa chọn `1-5` (`string`) | chọn `1-4` chạy chức năng; chọn `5` in `Đã lưu ca làm việc. Tạm biệt!` rồi dừng | nhập `abc`, `7`, `2.5` hoặc enter trống: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và hỏi lại |

## 2. Luồng chương trình

- Khởi tạo ds ban đầu bằng `make_orders()`.
- Lặp `while True`: in menu, đọc lựa chọn; sai `1-5` thì in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hỏi lại.
- Chọn `1`: in ds kèm stt + gọi `total_cod` để in tổng số đơn và tổng tiền thu hộ.
- Chọn `2`: nhập 4 thông tin, gọi `add_order` trong `try...except ValueError`; lỗi thì in `Lỗi: <thông báo>` và giữ nguyên ds.
- Chọn `3`: nhập mã đơn, gọi `find_order` dò từ đầu ds và dừng ngay khi gặp, in kết quả kèm số lần so sánh.
- Chọn `4`: nhập tên quận, gọi `count_by_district` đếm không phân biệt hoa thường, in kết quả.
- Chọn `5`: in `Đã lưu ca làm việc. Tạm biệt!` rồi `break`.

## 3. Số lần so sánh của tra cứu

| Trường hợp | 5 đơn mẫu | n đơn (tốt nhất) | n đơn (xấu nhất) |
|---|---:|---:|---:|
| Mã ở đầu | 1 | 1 | 1 |
| Mã ở cuối | 5 | n | n |
| Mã không có | 5 | n | n |

## 4. Big-O

| Chức năng | Big-O | Lý do |
|---|---|---|
| 1. Xem ds & tổng tiền | O(n) | Duyệt qua hết `n` đơn 1 lượt để in và cộng tiền |
| 2. Thêm đơn mới | O(n) | Duyệt ds kiểm tra trùng mã trước khi thêm vào cuối |
| 3. Tra cứu theo mã | O(n) | Xấu nhất (ở cuối hoặc không có) phải dò hết `n` đơn |
| 4. Đếm theo quận | O(n) | Kiểm tra hết `n` đơn để đếm |