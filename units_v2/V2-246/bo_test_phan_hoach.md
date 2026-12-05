# U231 · `settings_keys` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/log.py` (dòng 96–106)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U231_settings_keys.py`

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
