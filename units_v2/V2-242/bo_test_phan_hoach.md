# V2-242 · `ReadOnlyFlag.clean` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/mixins.py` (dòng 35–38)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_242_ReadOnlyFlag_clean.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.read_only` | P1: `False` → gọi và trả về `super().clean()`; P2: `True` → ném `forms.ValidationError("You are trying to change read-only data.")` | không có | không có biên số – kiểu bool, chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-242-BB-01 | `self.read_only`: P2 (`True`) | `form.read_only = True` | `form.clean()` | Ném `forms.ValidationError` với nội dung `"You are trying to change read-only data."` | Đúng như kết quả mong đợi | Pass |
| V2-242-BB-02 | `self.read_only`: P1 (`False`) | `form.read_only = False`, `super().clean()` trả về `{"name": "ok"}` | `form.clean()` | Trả về `{"name": "ok"}` | Đúng như kết quả mong đợi | Pass |
