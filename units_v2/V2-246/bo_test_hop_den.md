# Bộ kiểm thử Hộp đen hợp nhất — V2-246 (`settings_keys`)

- **File nguồn:** `src/pretalx/common/log.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_246_settings_keys.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `số form` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `form.Meta.json_fields`, `form.Meta.hierarkey_fields`, `form.Meta`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `số form` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: 0 → []; P2: >=1 | - | 0, 1, 2 |
| `form.Meta.json_fields` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: không có → bỏ; P2: dict {name: path} → 'path.name' | - | Không có biên số – chỉ phân hoạch |
| `form.Meta.hierarkey_fields` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: không có; P2: tuple tên → 'settings.name' | - | Không có biên số – chỉ phân hoạch |
| `form.Meta` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: tồn tại | P2: form không có Meta → AttributeError | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U231-BB-01` | Phân hoạch | số form: P2; form.Meta.json_fields: P2; form.Meta.hierarkey_fields: P2; form.Meta: P1 | FormA.Meta.json_fields={'a':'p'}, FormA.Meta.hierarkey_fields=('b',) | settings_keys(FormA) | Trả về ['p.a','settings.b'] (json trước hierarkey) | Đúng như kết quả mong đợi | **Pass** |
| `U231-BB-02` | Phân hoạch | số form: P2; form.Meta.json_fields: P1; form.Meta.hierarkey_fields: P1; form.Meta: P1 | FormA.Meta không khai báo json_fields/hierarkey_fields | settings_keys(FormA) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `U231-BB-03` | Phân hoạch | form.Meta: P2 | class không có Meta | settings_keys(object) | Ném AttributeError | Đúng như kết quả mong đợi | **Pass** |
| `U231-BB-04` | Biên | số form: P1 / số form 0 | - | settings_keys() | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `U231-BB-05` | Cận biên | số form: P2 / số form 1 | FormA.Meta.json_fields={'heading_font':'display_settings'} | settings_keys(FormA) | Trả về ['display_settings.heading_font'] | Đúng như kết quả mong đợi | **Pass** |
| `U231-BB-06` | Cận biên | số form: P2 / số form 2 | FormA json {'a':'p'} + hierarkey ('b',); FormB hierarkey ('c',) | settings_keys(FormA, FormB) | Trả về ['p.a','settings.b','settings.c'] (json trước hierarkey, theo thứ tự form) | Đúng như kết quả mong đợi | **Pass** |
