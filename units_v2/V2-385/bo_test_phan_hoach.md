# V2-385 · `SubmissionInfoForm.clean_tags` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/interfaces/forms/submission.py` (dòng 192–196)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_385_SubmissionInfoForm_clean_tags.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.cleaned_data.get("tags")` | P1: thiếu khóa / `None` / rỗng `[]`; P2: có ≥ 1 tag | | không có biên số – chỉ phân hoạch |
| `self.instance._state.adding` | P1: `True` (bản ghi mới); P2: `False` (bản ghi đã lưu) | | không có biên số – chỉ phân hoạch (`bool`) |
| `self.instance.tags.filter(is_public=False)` | P1: rỗng `[]`; P2: có ≥ 1 tag nội bộ | | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-385-BB-01 | `cleaned_data`: P1; `adding`: P1 | `cleaned_data = {}`, `adding = True` | `SubmissionInfoForm.clean_tags(form)` | `set()`, không gọi `instance.tags.filter` | Đúng như kết quả mong đợi | Pass |
| V2-385-BB-02 | `cleaned_data`: P2; `adding`: P1 | `cleaned_data = {"tags": ["pub1"]}`, `adding = True` | `SubmissionInfoForm.clean_tags(form)` | `{"pub1"}`, không gọi `instance.tags.filter` | Đúng như kết quả mong đợi | Pass |
| V2-385-BB-03 | `cleaned_data`: P1; `adding`: P2; private tags: P2 | `cleaned_data = {"tags": None}`, `adding = False`, `filter(is_public=False)` trả `["priv1"]` | `SubmissionInfoForm.clean_tags(form)` | `{"priv1"}` | Đúng như kết quả mong đợi | Pass |
| V2-385-BB-04 | `cleaned_data`: P2; `adding`: P2; private tags: P1 | `cleaned_data = {"tags": ["pub1"]}`, `adding = False`, `filter(is_public=False)` trả `[]` | `SubmissionInfoForm.clean_tags(form)` | `{"pub1"}` | Đúng như kết quả mong đợi | Pass |
| V2-385-BB-05 | `cleaned_data`: P2; `adding`: P2; private tags: P2 | `cleaned_data = {"tags": ["pub1", "shared"]}`, `adding = False`, `filter(is_public=False)` trả `["priv1", "shared"]` | `SubmissionInfoForm.clean_tags(form)` | `{"pub1", "priv1", "shared"}` | Đúng như kết quả mong đợi | Pass |
