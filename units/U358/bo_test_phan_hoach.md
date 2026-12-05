# U358 · `RemoveSpeakerForm.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/forms/submission.py` (dòng 45–48)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U358_RemoveSpeakerForm___init.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| can_delete_profile | P1: truthy (True, 1) -> giữ field delete_profile; P2: falsy (False mặc định, None, 0) -> bỏ field | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U358-BB-01 | can_delete_profile: P1 | - | RemoveSpeakerForm(can_delete_profile=True) | 'delete_profile' có trong form.fields, required=False | Đúng như kết quả mong đợi | Pass |
| U358-BB-02 | can_delete_profile: P2 | - | RemoveSpeakerForm(can_delete_profile=None, data={'delete_profile':'on'}) | Field 'delete_profile' bị bỏ; form.is_valid() True và cleaned_data không có 'delete_profile' | Đúng như kết quả mong đợi | Pass |
