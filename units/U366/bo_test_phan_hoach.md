# U366 · `SpeakerTable.render_speaker_type` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/tables/speaker.py` (dòng 318–321)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U366_SpeakerTable_render_speaker_type.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| record.is_managed | P1: True -> 'Managed'; P2: False/None -> 'Self-managed' | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U366-BB-01 | record.is_managed: P1 | profile is_managed=True | render_speaker_type(record) | 'Managed' | Đúng như kết quả mong đợi | Pass |
| U366-BB-02 | record.is_managed: P2 | is_managed=False | render_speaker_type(record) | 'Self-managed' | Đúng như kết quả mong đợi | Pass |
