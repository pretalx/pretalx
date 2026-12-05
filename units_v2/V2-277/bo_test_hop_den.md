# Bộ kiểm thử Hộp đen hợp nhất — V2-277 (`CRUDView.get_generic_title`)

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_277_CRUDView_get_generic_title.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `instance`, `self.model._meta.object_name`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `instance` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: đối tượng truthy → trả về str(instance); P2: None (mặc định) hoặc falsy → trả về self.model._meta.object_name | không có | không có biên số – chỉ phân hoạch |
| `self.model._meta.object_name` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: chuỗi tên model (ví dụ "Room") | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-277-BB-01` | Phân hoạch | instance: P1 | instance có __str__ trả về "Main Hall" | CRUDView.get_generic_title(self_gia, instance=obj) | Trả về "Main Hall" | Đúng như kết quả mong đợi | **Pass** |
| `V2-277-BB-02` | Phân hoạch | instance: P2 (None); model: P1 | self.model._meta.object_name = "Room" | CRUDView.get_generic_title(self_gia) | Trả về "Room" | Đúng như kết quả mong đợi | **Pass** |
| `V2-277-BB-03` | Phân hoạch | instance: P2 (falsy ""); model: P1 | self.model._meta.object_name = "Track" | CRUDView.get_generic_title(self_gia, instance="") | Trả về "Track" | Đúng như kết quả mong đợi | **Pass** |
