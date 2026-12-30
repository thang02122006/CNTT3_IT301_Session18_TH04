# Phân tích và thiết kế: bảng kê bưu phẩm Viettel Post

## 1. Input / Output

Hệ thống khởi tạo 3 bưu cục mẫu (Cầu Giấy, Hà Đông, Long Biên), mỗi bưu cục lưu danh sách các cặp (giờ nhận, mã bưu phẩm) đã sắp xếp tăng dần theo giờ. Mã bưu phẩm không phân biệt chữ hoa chữ thường và luôn được lưu dạng viết hoa.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| :--- | :--- | :--- | :--- |
| 1. Xem các bưu cục | Không nhập thêm | In từng bưu cục kèm số thứ tự và số lượng bưu phẩm hiện có (ví dụ: 1. Cầu Giấy: 3 bưu phẩm) | Khi có bưu cục rỗng vẫn in đúng 0 bưu phẩm |
| 2. Nhận bưu phẩm | Số thứ tự bưu cục (1..k), mã bưu phẩm (chuỗi VP + 4 chữ số), giờ nhận (chuỗi HH:MM từ 06:00 đến 21:00) | Thêm bưu phẩm vào cuối bưu cục tương ứng và in: Đã nhận MÃ tại bưu cục TÊN | Kiểm tra đúng thứ tự: sai bưu cục báo Lỗi: Bưu cục phải từ 1 đến k (báo trước dù mã và giờ cũng sai); sai mã báo Lỗi: Mã bưu phẩm phải có dạng VP và 4 chữ số; trùng mã ở bất kỳ bưu cục nào báo Lỗi: Mã bưu phẩm đã có: MÃ; sai giờ báo Lỗi: Giờ phải có dạng HH:MM từ 06:00 đến 21:00; giờ sớm hơn bưu phẩm cuối báo Lỗi: Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục (GIỜ) |
| 3. Xem bảng kê chung | Không nhập thêm | In toàn bộ bảng kê đã trộn theo giờ bằng show_rows, cuối cùng in: Tổng n bưu phẩm, c phép so sánh; dữ liệu gốc các bưu cục không thay đổi | Cùng giờ thì bưu cục đứng trước đi trước (VP1001 trước VP1002). Không bưu cục hoặc mọi bưu cục rỗng cho bảng kê rỗng và 0 phép so sánh. Một bưu cục trả bản sao list mới, không trỏ chung list gốc |
| 4. Xem bưu phẩm trong khung giờ | Giờ bắt đầu và giờ kết thúc (chuỗi HH:MM từ 06:00 đến 21:00) | In các bưu phẩm trong bảng kê chung có giờ từ bắt đầu đến kết thúc (tính cả hai đầu) bằng show_rows | Sai định dạng giờ báo Lỗi: Giờ phải có dạng HH:MM từ 06:00 đến 21:00. Giờ bắt đầu muộn hơn giờ kết thúc báo Lỗi: Giờ bắt đầu không được muộn hơn giờ kết thúc. Khung giờ không có bưu phẩm in: Không có bưu phẩm trong khung giờ này |
| 5. Thoát | Chuỗi 5 | In Tạm biệt! và kết thúc chương trình | Nhập lựa chọn menu chính ngoài 1..5 báo: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. Chương trình không dừng vì lỗi |

## 2. Luồng chương trình

Bước 1: Khởi tạo danh sách bưu cục mẫu offices bằng make_offices().

Bước 2: Vào vòng lặp chính while True, gọi show_menu() hiển thị 5 chức năng và đọc lựa chọn của người dùng (loại bỏ khoảng trắng hai đầu).

Bước 3: Xử lý theo lựa chọn:

- Nếu chọn 1 (Xem các bưu cục): duyệt qua offices bằng enumerate từ 1 và in tên bưu cục cùng số lượng bưu phẩm.
- Nếu chọn 2 (Nhận bưu phẩm): đọc số bưu cục, mã bưu phẩm, giờ nhận; gọi add_parcel trong khối try/except. Nếu hợp lệ in Đã nhận MÃ tại bưu cục TÊN; nếu gặp ValueError thì in Lỗi: kèm thông báo và giữ nguyên dữ liệu.
- Nếu chọn 3 (Xem bảng kê chung): gọi merge_all(offices) lấy cặp (rows, comparisons), in từng dòng bằng show_rows(rows) rồi in dòng Tổng n bưu phẩm, c phép so sánh.
- Nếu chọn 4 (Xem bưu phẩm trong khung giờ): đọc giờ bắt đầu và giờ kết thúc; gọi in_window trong khối try/except. Nếu danh sách rỗng in Không có bưu phẩm trong khung giờ này, ngược lại gọi show_rows(); nếu lỗi in Lỗi: kèm thông báo.
- Nếu chọn 5 (Thoát): in Tạm biệt! và thoát vòng lặp.
- Nếu nhập lựa chọn khác: in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.

Bước 4: Quay lại Bước 2 cho đến khi người dùng chọn 5.

## 3. Trộn lần lượt: giải thuật, lưu đồ, chạy tay

### Giải thuật merge_all từng bước

1. Khởi tạo danh sách kết quả rỗng merged = list rỗng và tổng số phép so sánh total_comparisons = 0.
2. Duyệt lần lượt từng bưu cục (tên, parcels) trong offices theo đúng thứ tự từ đầu đến cuối:
   - Gọi merge_two(merged, parcels) với merged đứng bên trái (left) và parcels đứng bên phải (right):
     - Khởi tạo result = list rỗng, i = 0, j = 0, comparisons = 0.
     - Trong khi i < len(left) và j < len(right): tăng comparisons thêm 1; nếu giờ của left tại i nhỏ hơn hoặc bằng giờ của right tại j thì thêm left tại i vào result và tăng i, ngược lại thêm right tại j và tăng j.
     - Nối phần còn dư của left từ i trở đi và của right từ j trở đi vào result.
     - Trả về (result, comparisons).
   - Cập nhật merged = result và cộng dồn total_comparisons += comparisons.
3. Sau khi trộn xong tất cả bưu cục, trả về (merged, total_comparisons).

Lưu ý: vì luôn bắt đầu từ merged rỗng và merge_two luôn tạo list result mới, ngay cả khi chỉ có 1 bưu cục thì kết quả trả về vẫn là list mới độc lập với list gốc của bưu cục đó.

### Lưu đồ merge_all

    Bắt đầu (offices)
            |
            v
    merged = list rỗng; total_comparisons = 0
            |
            v
    +--> Còn bưu cục tiếp theo (parcels) trong offices ? --(Sai)--> Trả về (merged, total_comparisons) -> Kết thúc
    |       | (Đúng)
    |       v
    |    Gọi merge_two(left=merged, right=parcels):
    |      result = rỗng; i = 0; j = 0; comparisons = 0
    |      Lặp khi i < len(left) và j < len(right):
    |        comparisons += 1
    |        Nếu left[i].giờ <= right[j].giờ:
    |            thêm left[i] vào result; i += 1
    |        Ngược lại:
    |            thêm right[j] vào result; j += 1
    |      Nối phần dư left[i:] và right[j:] vào result
    |       |
    |       v
    |    merged = result
    |    total_comparisons += comparisons
    +-------+

### Chạy tay trên dữ liệu mẫu

Dữ liệu 3 bưu cục ban đầu:

- Bưu cục 1 (Cầu Giấy): 07:10 VP1001, 08:40 VP1004, 10:05 VP1007.
- Bưu cục 2 (Hà Đông): 07:10 VP1002, 09:00 VP1005.
- Bưu cục 3 (Long Biên): 06:55 VP1003, 08:40 VP1006, 11:30 VP1008.

| Bước | Bưu cục trộn vào | Chi tiết so sánh trong merge_two | Bảng kê merged sau bước | Phép so sánh lượt này | Tổng phép so sánh |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Khởi tạo | Chưa trộn | Chưa chạy | Rỗng | 0 | 0 |
| Bưu cục 1 | Cầu Giấy (3) | left đang rỗng nên vòng while không chạy, chép thẳng 3 bưu phẩm | VP1001 (07:10), VP1004 (08:40), VP1007 (10:05) | 0 | 0 |
| Bưu cục 2 | Hà Đông (2) | 4 lần so: 07:10 <= 07:10 (lấy VP1001), 08:40 <= 07:10 (VP1002), 08:40 <= 09:00 (VP1004), 10:05 <= 09:00 (VP1005); nối dư VP1007 | VP1001 (07:10), VP1002 (07:10), VP1004 (08:40), VP1005 (09:00), VP1007 (10:05) | 4 | 4 |
| Bưu cục 3 | Long Biên (3) | 7 lần so: 07:10 <= 06:55 (VP1003), 07:10 <= 08:40 (VP1001), 07:10 <= 08:40 (VP1002), 08:40 <= 08:40 (VP1004), 09:00 <= 08:40 (VP1006), 09:00 <= 11:30 (VP1005), 10:05 <= 11:30 (VP1007); nối dư VP1008 | VP1003 (06:55), VP1001 (07:10), VP1002 (07:10), VP1004 (08:40), VP1006 (08:40), VP1005 (09:00), VP1007 (10:05), VP1008 (11:30) | 7 | 11 |

Tổng số phép so sánh tích lũy sau từng bưu cục lần lượt là 0, 4 và 11.

## 4. Quy định cùng giờ

Quy định cùng giờ yêu cầu: hai bưu phẩm có cùng giờ nhận thì bưu phẩm của bưu cục đứng trước trong danh sách offices luôn phải đứng trước (và nếu cùng một bưu cục thì giữ nguyên thứ tự nhận). Điều này được bảo đảm đồng thời bởi hai yếu tố:

1. Thứ tự trộn từ đầu đến cuối trong merge_all: ở mỗi lần gọi merge_two(merged, parcels), danh sách merged (bên trái) luôn chỉ chứa bưu phẩm của các bưu cục đứng trước (từ 1 đến t - 1), còn parcels (bên phải) là bưu cục thứ t đứng sau.
2. Điều kiện so sánh nhỏ hơn hoặc bằng (<=) trong merge_two: khi gặp hai phần tử cùng giờ (left tại i có giờ bằng right tại j), biểu thức left <= right cho kết quả True nên thuật toán luôn chọn phần tử ở bên trái (merged - thuộc bưu cục đứng trước) đưa vào bảng kê trước, rồi mới tới phần tử ở bên phải. Ví dụ: VP1001 (Cầu Giấy, 07:10) đứng trước VP1002 (Hà Đông, 07:10); VP1004 (Cầu Giấy, 08:40) đứng trước VP1006 (Long Biên, 08:40).

## 5. Chi phí khi có k bưu cục

Giả sử có k bưu cục, mỗi bưu cục có m bưu phẩm (tổng cộng N = k * m bưu phẩm). Khi trộn lần lượt từng bưu cục vào danh sách kết quả merged:

- Lần 1 (trộn 0 với m): chép m phần tử.
- Lần 2 (trộn m với m): chép 2m phần tử.
- Lần 3 (trộn 2m với m): chép 3m phần tử.
- ...
- Lần k (trộn (k - 1)m với m): chép k * m phần tử.

Tổng số phần tử phải chép qua cả quá trình là:

    m + 2m + 3m + ... + k*m = m * k * (k + 1) / 2

Giá trị này cỡ k^2 * m / 2, tức độ phức tạp O(k^2 * m) (hay O(k * N)). Nguyên nhân tốn kém là các bưu phẩm của những bưu cục đầu tiên bị sao chép đi sao chép lại tới k lần.

Gợi ý cách trộn khác tốn ít chi phí hơn:

- Cách 1 - Trộn theo cặp dạng cây nhị phân (chia để trị): thay vì trộn dồn vào một danh sách lớn dần, ta ghép từng cặp bưu cục kề nhau (bưu cục 1 với 2, bưu cục 3 với 4, ...) để thu được k/2 danh sách dài 2m; vòng tiếp theo lại trộn từng cặp thành k/4 danh sách dài 4m; lặp lại khoảng log2(k) tầng cho đến khi còn 1 bảng kê chung. Ở mỗi tầng mọi bưu phẩm chỉ bị chép đúng 1 lần (tổng k * m), nên tổng số phần tử được chép giảm xuống cỡ k * m * log2(k) hay O(N log k), đồng thời vẫn giữ nguyên tính ổn định cùng giờ nếu luôn đặt nửa có chỉ số bưu cục nhỏ hơn ở bên trái.
- Cách 2 - Trộn k nhánh bằng hàng đợi ưu tiên (Min-Heap kích thước k): đưa phần tử đầu của mỗi bưu cục kèm chỉ số bưu cục vào Min-Heap; mỗi bước lấy phần tử giờ nhỏ nhất (cùng giờ ưu tiên chỉ số bưu cục nhỏ hơn) ra kết quả rồi nạp phần tử kế tiếp của bưu cục đó vào heap. Mỗi phần tử chỉ được chép đúng 1 lần, tổng thời gian O(N log k).
