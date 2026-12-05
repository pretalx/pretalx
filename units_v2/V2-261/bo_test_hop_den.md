# Bộ kiểm thử Hộp đen hợp nhất — V2-261 (`BooleanFilter.selected_values`)

- **File nguồn:** `src/pretalx/common/tables/filters.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_261_BooleanFilter_selected_values.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `value`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `value` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: None → [EMPTY_VALUE]; P2: True (hoặc truthy khác None) → ["true"]; P3: False (hoặc falsy khác None) → ["false"] | không có | bool/None – không có biên số |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-261-BB-01` | Phân hoạch | value: P1 | fake = SimpleNamespace() | BooleanFilter.selected_values(fake, None) | [EMPTY_VALUE] (["__none__"]) | Đúng như kết quả mong đợi | **Pass** |
| `V2-261-BB-02` | Phân hoạch | value: P2 | fake = SimpleNamespace() | BooleanFilter.selected_values(fake, True) | ["true"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-261-BB-03` | Phân hoạch | value: P3 | fake = SimpleNamespace() | BooleanFilter.selected_values(fake, False) | ["false"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-261-BB-04` | Phân hoạch | value: P3 (falsy khác None) | fake = SimpleNamespace() | BooleanFilter.selected_values(fake, 0) | ["false"] | Đúng như kết quả mong đợi | **Pass** |
