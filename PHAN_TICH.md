# Phân tích và thiết kế: sổ quỹ Circle K

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) |Lựa chọn 1 |Danh sách giao dịch kèm số dư từng dòng | |
| 2 |Loại THU/CHI, số tiền |Mã giao dịch mới và số dư | |
| 3 (2 báo cáo) |Lựa chọn 1 hoặc 2 |	Tổng thu chi hoặc top 3 khoản chi | |
| 4 | 	Không cần nhập| Bảng thời gian và bộ nhớ| |
| Menu chính, menu phụ |Lựa chọn chức năng |Chuyển chức năng hoặc thông báo lỗi | |

## 2. Luồng chương trình
Khởi tạo sổ quỹ bằng make_book().
Hiển thị menu chính.
Nhận lựa chọn từ người dùng.
Kiểm tra lựa chọn:
- 1: Xem sổ quỹ.
- 2: Ghi giao dịch.
- 3: Báo cáo.
- 4: Đo hiệu năng.
- 5: Thoát chương trình
Nếu lựa chọn không hợp lệ, thông báo và quay lại menu.
Nếu chưa thoát, tiếp tục vòng lặp.
## 3. Hai cách tính số dư từng dòng

| Cách | Số phép cộng với n giao dịch | Big-O | Ước tính với 40.000 |
|---|---|---|---|
| Cộng lại từ đầu cho mỗi dòng | | | |
| Một lượt duyệt | | | |

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo:

| n | Tính số dư (ms) | getsizeof list sổ (byte) |
|---|---|---|
| 20.000 | 8| 9|
| 40.000 | 8| 10|
| 80.000 | 8| 12|

Nhận xét:
