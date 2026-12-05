# U364 · `SpeakerInformationTable.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/tables/speaker.py` (dòng 63–67)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U364_SpeakerInformationTable___init.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| event.has_active_tracks | P1: True -> giữ cột limit_tracks; P2: False -> exclude 'limit_tracks' | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U364-BB-01 | event.has_active_tracks: P1 | event có track, feature use_tracks bật; trước đó đã tạo 1 bảng với event không dùng track | SpeakerInformationTable(data=qs, event=event, user=orga) | 'limit_tracks' không có trong table.exclude (Meta.exclude không bị mutate) | Đúng như kết quả mong đợi | Pass |
| U364-BB-02 | event.has_active_tracks: P2 | event không dùng track | SpeakerInformationTable(data=qs, event=event, user=orga) | 'limit_tracks' có trong table.exclude | Đúng như kết quả mong đợi | Pass |
