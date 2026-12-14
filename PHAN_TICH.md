# Phân tích và thiết kế: VoltGo Station

## 1. Lựa chọn cấu trúc dữ liệu cho từng chức năng

| Chức năng | Cấu trúc dữ liệu chọn | Big-O thao tác chính | Lý do lựa chọn | Phương án đã loại bỏ & lý do |
|---|---|---|---|---|
| **Hàng chờ ưu tiên & hàng chờ thường (`TramSac`)** | `LinkedQueue` (danh sách liên kết đơn có `head`, `tail`, `_size`) | `enqueue`: $O(1)$<br>`dequeue`: $O(1)$<br>`roi_hang`: $O(n)$ | Đảm bảo nguyên tắc vào trước – ra trước (FIFO) và chi phí $O(1)$ tuyệt đối khi thêm cuối và lấy đầu hàng mà không cần dịch chuyển phần tử. | `list` của Python: thao tác `pop(0)` lấy xe đầu hàng tốn $O(n)$ do phải dịch toàn bộ phần tử phía sau sang trái. |
| **Lịch sử 5 xe vừa gọi (`gan_day`)** | `collections.deque(maxlen=5)` | `append`: $O(1)$ | Tự động giữ đúng 5 xe gọi gần nhất; khi thêm xe thứ 6, xe cũ nhất ở đầu trái tự động bị đẩy bỏ trong $O(1)$ mà không cần tự viết logic xóa. | `list` cắt lát `ds[-5:]` hoặc `del ds[0]`: tốn $O(n)$ và phải kiểm tra độ dài thủ công sau mỗi lần gọi xe. |
| **Hoàn tác / Làm lại lịch sạc (`_lich_su`, `_lam_lai`)** | Hai ngăn xếp `LinkedStack` (đỉnh ở `head`) | `push`, `pop`, `peek`, `clear`: $O(1)$ | Thao tác gần nhất luôn cần được hoàn tác trước tiên (LIFO). Hai ngăn xếp phối hợp giúp chuyển trạng thái qua lại và xóa nhánh làm lại (`clear`) trong $O(1)$. | Lưu bản sao toàn bộ `ds_lich` sau mỗi bước: tốn bộ nhớ $O(k \cdot n)$ và thời gian sao chép $O(n)$ cho mỗi thao tác. |
| **Danh sách lượt đặt lịch (`ds_lich`)** | `list` Python | Thêm cuối: $O(1)$ khấu hao<br>Chèn/xóa tại `vi_tri`: $O(n)$ | Cần lưu thứ tự lượt sạc trong ngày và hỗ trợ chèn lại đúng chỉ số `vi_tri` khi hoàn tác thao tác hủy lịch (`insert(vi_tri, bien_so)`). | `LinkedQueue`: không hỗ trợ truy cập và chèn trực tiếp theo chỉ số `vi_tri` khi khôi phục lịch đã hủy. |

## 2. Độ phức tạp (Big-O) các phương thức chính

* **`LinkedQueue` (`ctdl.py`):**
  * `enqueue(value)`, `dequeue()`, `peek()`, `is_empty()`, `size()`: **$O(1)$** (chỉ thao tác trực tiếp trên con trỏ `head`, `tail` và biến `_size`).
  * `roi_hang(value)`, `to_list()`: **$O(n)$** (duyệt tuyến tính từ `head` tối đa qua $n$ nút).
* **`LinkedStack` (`ctdl.py`):**
  * `push(value)`, `pop()`, `peek()`, `is_empty()`, `size()`, `clear()`: **$O(1)$** (mọi thao tác đều thực hiện tại đỉnh `head`).
* **`LichSac` (`lich_sac.py`):**
  * `dat_lich(bien_so)`: **$O(n)$** (do kiểm tra trùng biển số trong `ds_lich`; thao tác đẩy vào `_lich_su` và `clear()` `_lam_lai` là $O(1)$).
  * `huy_lich(bien_so)`: **$O(n)$** (tìm chỉ số `index` và xóa phần tử trong `list`).
  * `hoan_tac()`, `lam_lai()`: **$O(1)$** nếu thao tác ở cuối danh sách (`"dat"`), hoặc **$O(n)$** trong trường hợp xấu nhất khi chèn/xóa ở đầu `ds_lich` (`"huy"`).
* **`TramSac` (`tram_sac.py`):**
  * `goi_xe()`, `so_xe_cho()`: **$O(1)$** (chỉ gọi `dequeue()`, `size()` trên `LinkedQueue` và `append()` trên `deque`).
  * `xe_den(bien_so_text, pin_text)`: **$O(n)$** (do kiểm tra trùng biển số trên hai hàng chờ qua `to_list()`).
  * `roi_hang(bien_so_text)`: **$O(n)$** (duyệt tìm biển số ở hàng ưu tiên, sau đó hàng thường).
* **`tien_sac(kwh, bang_gia)` (`tien_sac.py`):**
  * **$O(B)$** với $B$ là số bậc giá trong `bang_gia` (mỗi lần gọi đệ quy xử lý xong 1 bậc và cắt `bang_gia[1:]`; với bảng giá mặc định 3 bậc, độ phức tạp là $O(1)$).
* **`bo_phien_xong(ds_phien)` (`ai_thong_ke.py`):**
  * **$O(n)$** thời gian và **$O(n)$** không gian bộ nhớ phụ (duyệt qua $n$ phiên sạc đúng một lần để tạo danh sách kết quả mới).

## 3. Kết quả đo hiệu năng lấy hết phần tử (`FR-09`)

Phiên bản Python và môi trường đo: Python 3.11, Windows 11.

| n | `list.pop(0)` (ms) | `LinkedQueue` (ms) | `deque` (ms) |
|---|---|---|---|
| 20000 | 40.5 | 5.9 | 1.3 |
| 40000 | 131.8 | 16.5 | 1.8 |
| 80000 | 548.5 | 33.2 | 3.6 |

**Nhận xét khi kích thước `n` tăng gấp đôi ($20.000 \rightarrow 40.000 \rightarrow 80.000$):**
* **`list.pop(0)`:** Thời gian chạy tăng xấp xỉ **4 lần** mỗi khi $n$ tăng gấp đôi (từ ~41 ms lên ~132 ms rồi ~549 ms). Nguyên nhân là mỗi lần xóa phần tử ở chỉ số `0` tốn $O(n)$ để dồn toàn bộ phần tử còn lại sang trái, nên tổng chi phí lấy hết $n$ phần tử là **$O(n^2)$**.
* **`LinkedQueue.dequeue()`:** Thời gian chạy tăng tuyến tính khoảng **2 lần** mỗi khi $n$ gấp đôi (từ ~5.9 ms lên ~8.0 ms rồi ~16.5 ms), đúng với độ phức tạp tổng **$O(n)$** vì mỗi lần `dequeue()` chỉ dời con trỏ `head` trong $O(1)$.
* **`collections.deque.popleft()`:** Thời gian chạy cũng tăng tuyến tính khoảng **2 lần** (**$O(n)$**) nhưng nhanh hơn `LinkedQueue` khoảng 9–10 lần do `deque` được cài đặt bằng mã C tối ưu bên trong CPython và lưu trữ theo các khối nhớ liền kề.

## 4. Phân tích và đánh giá ba hàm AI (`ai_thong_ke.py`)

| Hàm | Quyết định | Phân tích kỹ thuật & Lý do |
|---|---|---|
| **`ai_tong_kwh(ds_phien)`** | **Giữ** | Duyệt một vòng qua danh sách phiên sạc và cộng dồn `phien["kwh"]`. Đạt độ phức tạp tối ưu $O(n)$, trả về `0` khi danh sách rỗng và không làm biến đổi dữ liệu đầu vào. |
| **`ai_bo_phien_xong(ds_phien)`** | **Loại bỏ & Sửa** | Mắc 3 lỗi nghiêm trọng:<br>1. **Phá hỏng dữ liệu gốc:** Gọi `ds_phien.remove(phien)` làm thay đổi trực tiếp list truyền vào (vi phạm yêu cầu).<br>2. **Bỏ sót phần tử (lỗi logic):** Khi xóa phần tử đang duyệt trong vòng lặp `for`, các phần tử phía sau bị dồn lên trước khiến vòng lặp nhảy qua phần tử kế tiếp (ví dụ nếu có hai phiên `"xong"` đứng liền nhau, phiên thứ hai sẽ bị bỏ sót).<br>3. **Hiệu năng kém ($O(n^2)$):** Mỗi lần gọi `.remove()` phải tìm và dịch mảng. Bản sửa `bo_phien_xong` dùng list comprehension tạo list mới trong $O(n)$. |
| **`ai_dem_luot(ds_bien_so)`** | **Sửa (nếu dùng thực tế)** | Tuy trả về đúng thứ tự xuất hiện đầu tiên nhưng độ phức tạp lên tới **$O(n^2)$** do ở mỗi vòng lặp đều dựng list `[cap[0] for cap in ket_qua]` và gọi `ds_bien_so.count(bs)` duyệt lại toàn bộ danh sách từ đầu. Có thể tối ưu xuống $O(n)$ bằng cách đếm tần suất trước rồi duyệt lại theo thứ tự xuất hiện. |