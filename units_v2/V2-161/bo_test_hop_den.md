# Bộ kiểm thử Hộp đen hợp nhất — V2-161 (`PretalxTable.configuration_form`)

- **File nguồn:** `src/pretalx/common/tables/table.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_161_PretalxTable_configuration_form.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.available_columns` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `len(available_columns)`: 0 (biên `> 0` sai), 1 (cận biên `0+1`, `> 0` đúng).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.configurable`, `self.default_columns`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.configurable` | bool | Norm (mặc định hợp lệ) | P1: False → trả về None; P2: True → tiếp tục kiểm tra cột | Không có | Không có biên số – chỉ phân hoạch |
| `self.default_columns` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: falsy ([] hoặc None); P2: truthy (VD: ['title']) | Không có | Không có biên số – chỉ phân hoạch |
| `self.available_columns` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng (len == 0); P2: không rỗng (len > 0) | Không có | `len(available_columns)`: 0 (biên `> 0` sai), 1 (cận biên `0+1`, `> 0` đúng) |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-161-BB-01` | Phân hoạch | configurable: P1 (False) | configurable=False, default_columns=['title'], available_columns=['col1'] | PretalxTable.configuration_form.func(self) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-161-BB-02` | Phân hoạch | configurable: P2; default_columns: P1; available_columns: P1 | configurable=True, default_columns=[], available_columns=[] | PretalxTable.configuration_form.func(self) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-161-BB-03` | Phân hoạch | configurable: P2; default_columns: P2; available_columns: P1 | configurable=True, default_columns=['title'], available_columns=[] | PretalxTable.configuration_form.func(self) | Trả về TablePreferencesForm(table=self) | Đúng như kết quả mong đợi | **Pass** |
| `V2-161-BB-04` | Phân hoạch | configurable: P2; default_columns: P1; available_columns: P2 | configurable=True, default_columns=[], available_columns=['extra'] | PretalxTable.configuration_form.func(self) | Trả về TablePreferencesForm(table=self) | Đúng như kết quả mong đợi | **Pass** |
| `V2-161-BB-05` | Phân hoạch | configurable: P2; default_columns: P2; available_columns: P2 | configurable=True, default_columns=['title'], available_columns=['extra'] | PretalxTable.configuration_form.func(self) | Trả về TablePreferencesForm(table=self) | Đúng như kết quả mong đợi | **Pass** |
| `V2-161-BB-06` | Biên | len(available_columns) = 0 (ngưỡng > 0 sai) | configurable=True, default_columns=[], available_columns=[] | PretalxTable.configuration_form.func(self) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-161-BB-07` | Cận biên | len(available_columns) = 1 (0 + 1, ngưỡng > 0 đúng) | configurable=True, default_columns=[], available_columns=['col1'] | PretalxTable.configuration_form.func(self) | Trả về TablePreferencesForm(table=self) | Đúng như kết quả mong đợi | **Pass** |
