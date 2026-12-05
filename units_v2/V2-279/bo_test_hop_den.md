# Bộ kiểm thử Hộp đen hợp nhất — V2-279 (`OrgaCRUDView.get_generic_permission_object`)

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_279_OrgaCRUDView_get_generic_permission_object.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.event`, `self.request (thuộc tính organiser, khi self.event là None)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.event` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có đối tượng sự kiện (truthy) → trả về self.event; P2: None (falsy) → xét self.request.organiser | không có | không có biên số – chỉ phân hoạch |
| `self.request (thuộc tính organiser, khi self.event là None)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có thuộc tính organiser khác None → trả về organiser; P2: không có thuộc tính organiser hoặc organiser=None → trả về None | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-279-BB-01` | Phân hoạch | self.event: P1 | self.event = event_obj, self.request = SimpleNamespace(organiser=org_obj) | OrgaCRUDView.get_generic_permission_object(view) | Trả về event_obj | Đúng như kết quả mong đợi | **Pass** |
| `V2-279-BB-02` | Phân hoạch | self.event: P2; self.request.organiser: P1 | self.event = None, self.request = SimpleNamespace(organiser=org_obj) | OrgaCRUDView.get_generic_permission_object(view) | Trả về org_obj | Đúng như kết quả mong đợi | **Pass** |
| `V2-279-BB-03` | Phân hoạch | self.event: P2; self.request.organiser: P2 | self.event = None, self.request = SimpleNamespace() (không có thuộc tính organiser) | OrgaCRUDView.get_generic_permission_object(view) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
