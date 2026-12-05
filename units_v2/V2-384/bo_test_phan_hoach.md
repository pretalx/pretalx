# V2-384 · `ReviewScoreCategoryForm.get_label_fields` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/interfaces/forms/review.py` (dòng 181–184)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_384_ReviewScoreCategoryForm_get_label_fields.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.label_fields` | P1: rỗng `[]`; P2: có ≥ 1 phần tử `{"score": obj(id=...)}` | | độ dài `self.label_fields`: 0 (biên dưới), 1 (cận biên), 2 (nhiều phần tử) |
| trường `self[f"value_{id}"]`, `self[f"label_{id}"]` | P1: tồn tại đủ cả hai khóa cho mọi `score_id` | P2: thiếu khóa `value_{id}` hoặc `label_{id}` → `KeyError` | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-384-BB-01 | `self.label_fields`: P1 | `self.label_fields = []` | `list(ReviewScoreCategoryForm.get_label_fields(fake_self))` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-384-BB-02 | `self.label_fields`: P2; trường: P1 | `label_fields` có 2 score (`id=10`, `id=20`), `self` có đủ `value_10/label_10/value_20/label_20` | `list(ReviewScoreCategoryForm.get_label_fields(fake_self))` | `[(v10, l10), (v20, l20)]` | Đúng như kết quả mong đợi | Pass |
| V2-384-BB-03 | `self.label_fields`: P2; trường: P2 | `label_fields` có score `id=99`, `self` thiếu `"label_99"` | `list(ReviewScoreCategoryForm.get_label_fields(fake_self))` | Ném `KeyError` | Đúng như kết quả mong đợi | Pass |
