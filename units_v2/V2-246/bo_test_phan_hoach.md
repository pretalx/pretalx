# U231 · `settings_keys` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/log.py` (dòng 96–106)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U231_settings_keys.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `số form`, `form.Meta.json_fields`, `form.Meta.hierarkey_fields`, `form.Meta`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`số form`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| số form | P1: 0 → []; P2: >=1 | - | 0, 1, 2 |
| form.Meta.json_fields | P1: không có → bỏ; P2: dict {name: path} → 'path.name' | - | không có biên số – chỉ phân hoạch |
| form.Meta.hierarkey_fields | P1: không có; P2: tuple tên → 'settings.name' | - | không có biên số – chỉ phân hoạch |
| form.Meta | P1: tồn tại | P2: form không có Meta → AttributeError | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U231-BB-01 | số form: P2; form.Meta.json_fields: P2; form.Meta.hierarkey_fields: P2; form.Meta: P1 | FormA.Meta.json_fields={'a':'p'}, FormA.Meta.hierarkey_fields=('b',) | settings_keys(FormA) | Trả về ['p.a','settings.b'] (json trước hierarkey) | Đúng như kết quả mong đợi | Pass |
| U231-BB-02 | số form: P2; form.Meta.json_fields: P1; form.Meta.hierarkey_fields: P1; form.Meta: P1 | FormA.Meta không khai báo json_fields/hierarkey_fields | settings_keys(FormA) | Trả về [] | Đúng như kết quả mong đợi | Pass |
| U231-BB-03 | form.Meta: P2 | class không có Meta | settings_keys(object) | Ném AttributeError | Đúng như kết quả mong đợi | Pass |
