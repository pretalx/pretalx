# V2-201 · `event_speaker_urls` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/agenda/html_export.py` (dòng 93–96)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_201_event_speaker_urls.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `event.speakers` | P1: danh sách rỗng `[]` → generator rỗng; P2: danh sách có ≥ 1 speaker có đủ `urls.public` và `urls.talks_ical` → yield 2 URL mỗi speaker | P3: `None` (không iterable) → `TypeError`; P4: speaker thiếu thuộc tính `urls` → `AttributeError` | số phần tử `len(event.speakers)`: 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-201-BB-01 | event.speakers: P1 | `event.speakers = []` | `list(event_speaker_urls(event))` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-201-BB-02 | event.speakers: P2 | `event.speakers` gồm 2 speaker có `urls.public` và `urls.talks_ical` | `list(event_speaker_urls(event))` | `[s1.public, s1.ical, s2.public, s2.ical]` | Đúng như kết quả mong đợi | Pass |
| V2-201-BB-03 | event.speakers: P3 (Invalid) | `event.speakers = None` | `list(event_speaker_urls(event))` | Ném `TypeError` | Đúng như kết quả mong đợi | Pass |
| V2-201-BB-04 | event.speakers: P4 (Invalid) | `event.speakers` chứa speaker không có `urls` | `list(event_speaker_urls(event))` | Ném `AttributeError` | Đúng như kết quả mong đợi | Pass |
