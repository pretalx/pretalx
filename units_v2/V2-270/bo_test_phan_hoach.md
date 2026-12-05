# V2-270 · `I18nStrJSONEncoder.default` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/text/serialize.py` (dòng 33–36)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_270_I18nStrJSONEncoder_default.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| obj | P1: thể hiện của `LazyI18nString` → trả về `str(obj)`; P2: không phải `LazyI18nString` nhưng lớp cha `I18nJSONEncoder.default` xử lý được | P3: không phải `LazyI18nString` và không thể serialize thành JSON → `TypeError` từ lớp cha | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-270-BB-01 | obj: P1 | Ngôn ngữ kích hoạt `en`, `I18nStrJSONEncoder()` | `encoder.default(LazyI18nString({"en": "Hello", "de": "Hallo"}))` | Trả về `"Hello"` (kiểu `str`) | Đúng như kết quả mong đợi | Pass |
| V2-270-BB-02 | obj: P2 | Stub `I18nJSONEncoder.default` trả về `"super-result"` | `encoder.default(custom_obj)` | Ủy quyền và trả về `"super-result"` từ `super().default(custom_obj)` | Đúng như kết quả mong đợi | Pass |
| V2-270-BB-03 | obj: P3 | `I18nStrJSONEncoder()` không stub | `encoder.default(object())` | Ném `TypeError` do không thể JSON-serialize | Đúng như kết quả mong đợi | Pass |
