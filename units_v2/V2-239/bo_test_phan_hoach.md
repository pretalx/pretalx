# V2-239 · `CssField.bound_data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 244–248)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_239_CssField_bound_data.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.disabled` | P1: `True` → trả về `initial`; P2: `False` → giải nén `data` và trả về `[initial, text]` | không có | không có biên số – kiểu bool |
| `data` (khi `disabled=False`) | P1: chứa văn bản CSS (vd. `[None, "body { color: red; }"]`); P2: văn bản rỗng / `None` (vd. `[None, ""]`) | không có | không có biên số – ủy quyền `_unpack` |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-239-BB-01 | `self.disabled`: P1 (`True`) | `field.disabled = True` | `field.bound_data([None, "body{}"], "init.css")` | Trả về `"init.css"` | Đúng như kết quả mong đợi | Pass |
| V2-239-BB-02 | `self.disabled`: P2 (`False`); `data`: P1 | `field.disabled = False`, `_unpack` trả `(None, "body { color: red; }")` | `field.bound_data([None, "body { color: red; }"], "init.css")` | Trả về `["init.css", "body { color: red; }"]` | Đúng như kết quả mong đợi | Pass |
| V2-239-BB-03 | `self.disabled`: P2 (`False`); `data`: P2 | `field.disabled = False`, `_unpack` trả `(None, "")` | `field.bound_data([None, ""], None)` | Trả về `[None, ""]` | Đúng như kết quả mong đợi | Pass |
