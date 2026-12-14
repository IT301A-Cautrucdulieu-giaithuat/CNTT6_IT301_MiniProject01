# Nhật ký sử dụng AI – VoltGo Station

## 1. Phạm vi áp dụng quy chế AI
* **Nhóm A (`ctdl.py`, `lich_sac.py`, `test_cua_toi.py` — `FR-01` đến `FR-04`):** Thực hiện thủ công theo quy định `AI-0`, nắm vững cơ chế quản lý con trỏ `head`, `tail`, `_size` và hai ngăn xếp `_lich_su`, `_lam_lai`.
* **Nhóm B (`tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py`, `ai_thong_ke.py` — `FR-05` đến `FR-11`):** Sử dụng AI hỗ trợ kiểm tra trường hợp biên, tối ưu đệ quy và đối chiếu định dạng giao diện CLI theo SRS.

## 2. Bảng đánh giá ba hàm AI (`ai_thong_ke.py` — `FR-11`)

| Tên hàm | Đánh giá | Vấn đề phát hiện | Hành động xử lý |
|---|---|---|---|
| `ai_tong_kwh(ds_phien)` | **Giữ** | Logic chính xác, độ phức tạp $O(n)$, không làm thay đổi danh sách đầu vào. | Giữ nguyên theo mã mẫu. |
| `ai_bo_phien_xong(ds_phien)` | **Loại bỏ** | Vừa sửa đổi trực tiếp `ds_phien` bằng `.remove()`, vừa bỏ sót phần tử khi hai phiên `"xong"` đứng cạnh nhau, độ phức tạp $O(n^2)$. | Viết lại hàm `bo_phien_xong(ds_phien)` trả về list mới bằng list comprehension trong $O(n)$. |
| `ai_dem_luot(ds_bien_so)` | **Sửa** | Trả về đúng kết quả nhưng hiệu năng $O(n^2)$ vì gọi `.count()` và tạo list tạm bên trong vòng lặp. | Ghi nhận hạn chế về độ phức tạp khi dữ liệu lớn. |

## 3. Các lỗi của AI và trường hợp biên đã kiểm chứng

1. **Lỗi AI viết sai trong `ai_bo_phien_xong`:**
   * **Dữ liệu thử kiểm chứng:**
     ```python
     ds = [
         {"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"},
         {"bien_so": "51K-222.22", "kwh": 15, "trang_thai": "xong"},
         {"bien_so": "51K-333.33", "kwh": 20, "trang_thai": "dang_sac"},
     ]
     ```
   * **Kết quả sai của hàm AI:** Khi xóa phần tử ở chỉ số `0` (`51K-111.11`), phần tử `51K-222.22` bị dồn lên chỉ số `0` nên vòng lặp nhảy thẳng sang chỉ số `1` (`51K-333.33`), làm sót lại phiên `"51K-222.22"` đã `"xong"` trong kết quả và làm hỏng luôn biến `ds` ban đầu.
   * **Kết quả bản sửa `bo_phien_xong(ds)`:** Trả về đúng `[{"bien_so": "51K-333.33", "kwh": 20, "trang_thai": "dang_sac"}]` và giữ nguyên 3 phần tử của `ds`.

2. **Các trường hợp biên đã kiểm chứng cho Nhóm B:**
   * **`TramSac.xe_den` (`FR-05`):** Kiểm tra đầu vào `pin_text` là kiểu `bool` (`True`/`False` — vốn là lớp con của `int` trong Python), chuỗi có khoảng trắng `" 19 "`, số âm `"-1"`, vượt ngưỡng `"101"`, chữ `"abc"`, và kiểm tra trùng biển số ở cả hai hàng chờ.
   * **`TramSac.goi_xe` (`FR-06`):** Kiểm tra chuỗi 5 xe ưu tiên `U1..U5` và 2 xe thường `T1, T2` cho ra đúng thứ tự `U1, U2, U3, T1, U4, U5, T2`; đồng thời kiểm tra khi đã gọi 3 xe ưu tiên nhưng hàng thường đang rỗng thì vẫn tiếp tục gọi xe ưu tiên.
   * **`tien_sac` (`FR-08`):** Kiểm tra `kwh = 0` trả về `0`, `kwh = 35` trả về `137500`, và kiểm tra bảng giá tùy chỉnh nhiều bậc bằng đệ quy thuần túy không dùng vòng lặp.