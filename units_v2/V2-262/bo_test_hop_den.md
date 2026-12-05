# Bộ kiểm thử Hộp đen hợp nhất — V2-262 (`TableFilterSet.is_set`)

- **File nguồn:** `src/pretalx/common/tables/filters.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_262_TableFilterSet_is_set.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `name / self.filters`, `trạng thái table_filter & self.values[name]`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `name / self.filters` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: name không có trong self.filters → False; P2: name có trong self.filters → đánh giá has_value(value) and not is_default(value) | không có | không có biên số – chỉ phân hoạch |
| `trạng thái table_filter & self.values[name]` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: has_value=True, is_default=False → True; P2: has_value=True, is_default=True → False; P3: has_value=False → False | P4: thiếu khóa name trong self.values → KeyError | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-262-BB-01` | Phân hoạch | name/filters: P1 | self.filters = {}, self.values = {} | is_set("unknown") | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-262-BB-02` | Phân hoạch | name/filters: P2; trạng thái: P1 | filters={"state": f} (has_value=True, is_default=False), values={"state": "acc"} | is_set("state") | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-262-BB-03` | Phân hoạch | name/filters: P2; trạng thái: P2 | filters={"state": f} (has_value=True, is_default=True), values={"state": "all"} | is_set("state") | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-262-BB-04` | Phân hoạch | name/filters: P2; trạng thái: P3 | filters={"state": f} (has_value=False, is_default=False), values={"state": None} | is_set("state") | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-262-BB-05` | Phân hoạch | name/filters: P2; trạng thái: P4 | filters={"state": f}, values={} | is_set("state") | Ném KeyError | Đúng như kết quả mong đợi | **Pass** |
