# U201 · `event_talk_urls` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/agenda/html_export.py` (dòng 83–90)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U201_event_talk_urls.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U201-BB-05 | Biên | event.talks (số talk): P1 (biên min=0) | event không có talk công khai | event.talks=[] | Generator rỗng: list(event_talk_urls(event)) == [] | Đúng như kết quả mong đợi | Pass |
| U201-BB-06 | Cận biên | event.talks (số talk): P2; talk.public_resources: P1 (cận biên min+1=1) | 1 talk, không resource | event.talks=[talk1] | Yield đúng 2 URL theo thứ tự: talk1.urls.public, talk1.urls.ical | Đúng như kết quả mong đợi | Pass |
