# V2-225 · `DedraftMixin.get_form_kwargs` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/flow/base.py` (dòng 354–358)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_225_DedraftMixin_get_form_kwargs.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.dedraft_submission` | P1: đối tượng submission truthy → chèn `result[self.dedraft_key] = self.dedraft_submission`; P2: `None` / falsy → giữ nguyên `result` từ lớp cha | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-225-BB-01 | `self.dedraft_submission`: P1 (truthy) | `super().get_form_kwargs()` trả về `{"initial": {}}`; `dedraft_key = "submission"`; `dedraft_submission = draft_obj` | `view.get_form_kwargs()` | `{"initial": {}, "submission": draft_obj}` | Đúng như kết quả mong đợi | Pass |
| V2-225-BB-02 | `self.dedraft_submission`: P2 (`None`) | `super().get_form_kwargs()` trả về `{"initial": {}}`; `dedraft_key = "submission"`; `dedraft_submission = None` | `view.get_form_kwargs()` | `{"initial": {}}` (không có khóa `"submission"`) | Đúng như kết quả mong đợi | Pass |
