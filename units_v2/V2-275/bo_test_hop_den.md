# Bộ kiểm thử Hộp đen hợp nhất — V2-275 (`CRUDView.get_reverse_kwargs`)

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_275_CRUDView_get_reverse_kwargs.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `instance`, `self.lookup_field`, `action`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `instance` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng truthy có thuộc tính self.lookup_field; P2: None (mặc định) hoặc giá trị falsy | P3: đối tượng truthy thiếu thuộc tính self.lookup_field → AttributeError | không có biên số – chỉ phân hoạch |
| `self.lookup_field` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: tên trường hợp lệ dạng str (ví dụ "pk", "slug") | không có | không có biên số – chỉ phân hoạch |
| `action` | date (ε = 1 ngày) | mốc ngày giữa miền hợp lệ | P1: chuỗi tên hành động bất kỳ (ví dụ "update", "list") | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-275-BB-01` | Phân hoạch | instance: P1; lookup_field: P1 ("pk"); action: P1 | self.lookup_field = "pk", instance = SimpleNamespace(pk=42) | CRUDView.get_reverse_kwargs(self_gia, "update", instance) | Trả về {"pk": 42} | Đúng như kết quả mong đợi | **Pass** |
| `V2-275-BB-02` | Phân hoạch | instance: P1; lookup_field: P1 ("slug"); action: P1 | self.lookup_field = "slug", instance = SimpleNamespace(slug="room-a") | CRUDView.get_reverse_kwargs(self_gia, "delete", instance) | Trả về {"slug": "room-a"} | Đúng như kết quả mong đợi | **Pass** |
| `V2-275-BB-03` | Phân hoạch | instance: P2 (None); lookup_field: P1; action: P1 | self.lookup_field = "pk" | CRUDView.get_reverse_kwargs(self_gia, "list") | Trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-275-BB-04` | Phân hoạch | instance: P3; lookup_field: P1; action: P1 | self.lookup_field = "slug", instance = SimpleNamespace(pk=1) | CRUDView.get_reverse_kwargs(self_gia, "update", instance) | Ném AttributeError | Đúng như kết quả mong đợi | **Pass** |
