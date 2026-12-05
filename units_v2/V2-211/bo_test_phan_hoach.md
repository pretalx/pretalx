# V2-211 · `DocumentedI18nField.to_representation` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/serializers/mixins.py` (dòng 32–36)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_211_DocumentedI18nField_to_representation.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.parent.context` | P1: có `override_locale` truthy (ví dụ `{"override_locale": "en"}`); P2: không có `override_locale` hoặc giá trị falsy (`{}`, `{"override_locale": ""}`); P3: `self.parent` là `None` hoặc `context` là `None` | — | không có biên số – chỉ phân hoạch |
| `value` | P1: đối tượng có biểu diễn chuỗi (`LazyI18nString`, `str`, đối tượng tùy biến) | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-211-BB-01 | self.parent.context: P1; value: P1 | `field.parent = SimpleNamespace(context={"override_locale": "de"})`; stub `super().to_representation` | `field.to_representation(value_obj)` | Trả về `str(value_obj)` và không gọi `super().to_representation` | Đúng như kết quả mong đợi | Pass |
| V2-211-BB-02 | self.parent.context: P2; value: P1 | `field.parent = SimpleNamespace(context={})`; stub `super().to_representation` trả về `{"en": "Hello"}` | `field.to_representation(value_obj)` | Trả về `{"en": "Hello"}` từ `super().to_representation` | Đúng như kết quả mong đợi | Pass |
| V2-211-BB-03 | self.parent.context: P3; value: P1 | `field.parent = None`; stub `super().to_representation` trả về `{"en": "Hello"}` | `field.to_representation(value_obj)` | Không lỗi `AttributeError`, ủy quyền `super().to_representation` và trả về `{"en": "Hello"}` | Đúng như kết quả mong đợi | Pass |
