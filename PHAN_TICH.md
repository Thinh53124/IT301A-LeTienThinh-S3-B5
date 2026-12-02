# Phân tích và thiết kế: nhật ký quẹt thẻ Viettel Tower
## 1. Input / Outputx
Input / Output
CN1 (Xem k lượt gần nhất): Nhập k (int > 0) -> In "*.  | " (mới nhất trước; k lớn hơn số lượt thì in hết). Sai -> "Lỗi: Số lượt phải là số nguyên dương".   
CN2 (Ghi lượt mới): Nhập mã thẻ (VT + 4 số) và giờ HH:MM (00:00-23:59) -> In "Đã ghi lượt  lúc . Tổng  lượt.". Lỗi (không đổi logs): "Lỗi: Mã thẻ phải gồm VT và 4 chữ số", "Lỗi: Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59", "Lỗi: Giờ quẹt không được sớm hơn lượt trước ()".   
CN3 (Tra cứu): Chọn 1 (nhập mã thẻ) -> "Thẻ  quẹt  lượt."; Chọn 2 -> "Giờ đông nhất: :00-:59 với  lượt."; Sai menu phụ -> "Lựa chọn không hợp lệ.".   
CN4 (Đo hiệu năng): Chạy n = 20000, 40000, 80000 -> In bảng ms và hệ số tăng so với n trước.   
Menu chính: Chọn 5 -> "Đã lưu nhật ký. Tạm biệt!" và thoát. Chọn sai -> "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.".

## 2. Luồng chương trình
1. Khởi tạo `logs = make_logs()` trong `main()`.
2. Vào vòng lặp `while True`:
   - Gọi `show_menu()` và đọc `choice` từ `input("Chọn chức năng (1-5): ").strip()`.
   - Nếu `choice == "1"`: gọi `latest_menu(logs)` -> kiểm tra `k` nguyên dương -> gọi `latest(logs, k)` -> in từng dòng `<i>. <HH:MM> | <mã thẻ>`.
   - Nếu `choice == "2"`: gọi `add_menu(logs)` -> đọc mã thẻ và giờ -> gọi `add_swipe(logs, card, time_text)` trong khối `try/except ValueError` -> in xác nhận hoặc thông báo `Lỗi: ...` (không sửa `logs` khi lỗi).
   - Nếu `choice == "3"`: gọi `search_menu(logs)` -> in menu phụ -> nếu `"1"` gọi `count_card(logs, card)`; nếu `"2"` gọi `busiest_hour(logs)`; khác thì in `Lựa chọn không hợp lệ.`.
   - Nếu `choice == "4"`: gọi `benchmark_menu()` -> gọi `benchmark(SIZES, ...)` -> in bảng thời gian (ms) và tỉ lệ tăng so với `n` trước đó.
   - Nếu `choice == "5"`: in `Đã lưu nhật ký. Tạm biệt!` và `break`.
   - Trường hợp khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và lặp lại.

## 3. Big-O
- Xem k lượt gần nhất (latest):
+ Thời gian: O(min(k, n))
+ Bộ nhớ phụ: O(min(k, n))
+ Lý do: Chỉ duyệt ngược tối đa min(k, n) phần tử cuối danh sách và tạo bản sao của các lượt được trả về.

- Ghi lượt quẹt (add_swipe):
+ Thời gian: O(1) (khấu hao)
+ Bộ nhớ phụ: O(1)
+ Lý do: Kiểm tra định dạng chuỗi độ dài cố định, so sánh với phần tử cuối logs[-1] và dùng append() thêm vào cuối list.

- Đếm theo thẻ (count_card):
+ Thời gian: O(n)
+ Bộ nhớ phụ: O(1)
+ Lý do: Duyệt tuyến tính toàn bộ n bản ghi trong nhật ký, chỉ dùng các biến đếm đơn lẻ.

- Giờ đông nhất (busiest_hour):
+ Thời gian: O(n)
+ Bộ nhớ phụ: O(1)
+ Lý do: Duyệt 1 lần qua n bản ghi để cộng dồn vào mảng cố định 24 phần tử ([0] * 24), sau đó duyệt qua 24 giờ để tìm giá trị lớn nhất.

## 4. Số đo trên máy
Python 3.12.10 (Windows).

|   n    |  Đếm lượt một thẻ (ms)   |    Giờ đông nhất (ms)    |
|--------|--------------------------|--------------------------|
| 20.000 |          0.81            |          1.49            |
| 40.000 |       1.68 (x2.1)        |       3.00 (x2.0)        |
| 80.000 |       3.41 (x2.0)        |       6.06 (x2.0)        |

Nhận xét:
- Khi `n` tăng gấp đôi (`20.000 -> 40.000 -> 80.000`), thời gian thực thi của cả hai hàm `count_card` và `busiest_hour` đều tăng khoảng **~2 lần (`x2.0`)**, khớp với độ phức tạp thời gian tuyến tính $O(n)$. Với 200.000 bản ghi, thời gian xử lý chỉ ở mức vài mili-giây đến vài chục mili-giây (nhanh hơn nhiều so với ngưỡng 3 giây).
- **Không kết luận từ một lần chạy** vì thời gian đo ở một lần đơn lẻ dễ bị nhiễu bởi bộ nhớ đệm (CPU cache), garbage collection, biến động tải nền của hệ điều hành hoặc lần chạy đầu tiên chưa làm nóng bộ nhớ; đo lặp lại và lấy trung bình giúp số liệu ổn định và đáng tin cậy hơn.