# Phân tích và thiết kế: sổ quỹ Circle K

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | `choice` (`str`: `"1"` hoặc `"2"`), nếu `"2"` nhập thêm `k` (`str` -> `int > 0`) | Cách 1: `<mã> | <loại> | <tiền> | số dư <tiền>`<br>Cách 2: `<mã> | <loại> | <tiền>` (mới nhất trước) | `Lỗi: Số giao dịch phải là số nguyên dương` (khi `k <= 0` hoặc không phải số nguyên) |
| 2 | `kind_text` (`str`: `"THU"`/`"CHI"`), `amount_text` (`str` -> `int > 0`) | `Đã ghi <mã>. Số dư: <tiền>` | `Lỗi: Loại giao dịch phải là THU hoặc CHI`<br>`Lỗi: Số tiền phải là số nguyên dương`<br>`Lỗi: Không đủ tiền trong quỹ: số dư <tiền>` |
| 3 (2 báo cáo) | `choice` (`str`: `"1"` hoặc `"2"`) | Cách 1: `Tổng thu: <tiền> | Tổng chi: <tiền> | Số dư: <tiền>`<br>Cách 2: `<stt>. <mã> | CHI | <tiền>` (tối đa 3 khoản) | `Chưa có khoản chi nào.` (khi không có giao dịch `CHI`) |
| 4 | Không nhập thêm | Bảng cột `n | tính số dư (ms) | getsizeof list sổ (byte)` cho `n = 20000, 40000, 80000` | Không có |
| Menu chính, menu phụ | `choice` (`str`) | Menu chính: `1`..`5` (chọn `5` in `Chốt ca với số dư <tiền>. Tạm biệt!` và thoát); Menu phụ: `1` hoặc `2` | Menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`<br>Menu phụ: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

1. Khởi tạo `book = make_book()`.
2. Lặp vô hạn:
   - Hiển thị menu chính (`show_menu()`), đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - Nếu `choice == "1"`: gọi `view_menu(book)` (đọc cách xem `1` hoặc `2`, kiểm tra hợp lệ và in danh sách).
   - Nếu `choice == "2"`: gọi `add_menu(book)` (đọc loại, số tiền; gọi `add_tx(...)`, bắt `ValueError` để in `Lỗi: ...`).
   - Nếu `choice == "3"`: gọi `report_menu(book)` (đọc cách báo cáo `1` hoặc `2`, gọi `totals` hoặc `top_expenses`).
   - Nếu `choice == "4"`: gọi `benchmark_menu()` (chạy `benchmark(SIZES)` và in bảng kết quả).
   - Nếu `choice == "5"`: in `f"Chốt ca với số dư {money(balance(book))}. Tạm biệt!"` và thoát vòng lặp.
   - Trường hợp khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Hai cách tính số dư từng dòng

| Cách | Số phép cộng với n giao dịch | Big-O | Ước tính với 40.000 |
|---|---|---|---|
| Cộng lại từ đầu cho mỗi dòng | 1 + 2 + \dots + n = \frac{n(n+1)}{2} | O(n^2) | ~800 triệu phép tính (~15 - 30 giây, gây đứng hình) |
| Một lượt duyệt | n | O(n) | 40.000 phép tính (~0.003 giây, tức thì) |

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo: Python 3.10

| n | Tính số dư (ms) | getsizeof list sổ (byte) |
|---|---|---|
| 20.000 | 3.67 | 173.016 |
| 40.000 | 18.57 | 351.064 |
| 80.000 | 37.99 | 711.960 |

Nhận xét:
- Khi n tăng gấp đôi, thời gian tính `balance` tăng xấp xỉ 2 lần (độ phức tạp tuyến tính O(n)) và `sys.getsizeof(book)` cũng tăng khoảng 2 lần do mảng con trỏ bên trong `list` cấp phát thêm bộ nhớ.
- `sys.getsizeof(book)` **không** tính kích thước của các `list` giao dịch con bên trong, mà chỉ tính kích thước của đối tượng `list` ngoài cùng và mảng tham chiếu (mỗi phần tử chiếm 8 byte trên hệ thống 64-bit).