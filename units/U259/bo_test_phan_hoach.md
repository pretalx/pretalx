# U259 · `TalkSlotOrgaSerializer.validate_description` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/serializers/schedule.py` (dòng 136–141)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U259_TalkSlotOrgaSerializer_validate_description.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.instance | P1: None (tạo mới); P2: slot không có submission (break/blocker) | P3: slot có submission | không có biên số – chỉ phân hoạch |
| value | P1: chuỗi bất kỳ (kể cả rỗng) |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U259-BB-01 | instance: P1; value: P1 | Serializer không instance (tạo mới) | value='Coffee break' | Trả về 'Coffee break' | Đúng như kết quả mong đợi | Pass |
| U259-BB-02 | instance: P2; value: P1 | Slot break submission=None | value='' (rỗng) | Trả về '' | Đúng như kết quả mong đợi | Pass |
| U259-BB-03 | instance: P3 | Slot gắn submission S | value='New text' | ValidationError 'Description can only be edited if there is no submission associated with the slot. Otherwise, update the submission abstract.' | Đúng như kết quả mong đợi | Pass |
