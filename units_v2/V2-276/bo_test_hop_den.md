# Bộ kiểm thử Hộp đen hợp nhất — V2-276 (`CRUDView.reverse`)

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_276_CRUDView_reverse.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.namespace`, `action`, `instance`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.namespace` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: chuỗi không rỗng (ví dụ "orga") → thêm tiền tố "{namespace}:"; P2: None hoặc "" → không thêm tiền tố | không có | không có biên số – chỉ phân hoạch |
| `action` | date (ε = 1 ngày) | mốc ngày giữa miền hợp lệ | P1: tên hành động hợp lệ (ví dụ "update", "list") | không có | không có biên số – chỉ phân hoạch |
| `instance` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng khác None (chuyển sang get_reverse_kwargs); P2: None (mặc định) | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-276-BB-01` | Phân hoạch | namespace: P1 ("orga"); action: P1; instance: P1 | Stub reverse, self.url_name="rooms", self.get_reverse_kwargs trả về {"pk": 5} | CRUDView.reverse(self_gia, "update", instance=obj) | Gọi reverse("orga:rooms.update", kwargs={"pk": 5}) và trả về URL từ reverse | Đúng như kết quả mong đợi | **Pass** |
| `V2-276-BB-02` | Phân hoạch | namespace: P2 (None); action: P1; instance: P2 (None) | Stub reverse, self.url_name="rooms", self.get_reverse_kwargs trả về {} | CRUDView.reverse(self_gia, "list") | Gọi reverse("rooms.list", kwargs={}) và trả về URL từ reverse | Đúng như kết quả mong đợi | **Pass** |
| `V2-276-BB-03` | Phân hoạch | namespace: P2 (""); action: P1; instance: P2 (None) | Stub reverse, self.url_name="tracks", self.get_reverse_kwargs trả về {} | CRUDView.reverse(self_gia, "create") | Gọi reverse("tracks.create", kwargs={}) và trả về URL từ reverse | Đúng như kết quả mong đợi | **Pass** |
