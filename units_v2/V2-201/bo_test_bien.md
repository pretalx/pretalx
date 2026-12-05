# V2-201 · `event_speaker_urls` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/agenda/html_export.py` (dòng 93–96)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_201_event_speaker_urls.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-201-BB-05 | Biên | `len(event.speakers) = 0` (min, 0 phần tử) | `event.speakers = []` | `list(event_speaker_urls(event))` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-201-BB-06 | Cận biên | `len(event.speakers) = 1` (min+1, 1 phần tử) | `event.speakers` gồm 1 speaker | `list(event_speaker_urls(event))` | Danh sách 2 URL (`[public, talks_ical]`) | Đúng như kết quả mong đợi | Pass |
| V2-201-BB-07 | Cận biên | `len(event.speakers) = 2` (lặp nhiều lần, 2 phần tử) | `event.speakers` gồm 2 speaker | `list(event_speaker_urls(event))` | Danh sách 4 URL đúng thứ tự | Đúng như kết quả mong đợi | Pass |
