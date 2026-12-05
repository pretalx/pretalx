# U002 · `copy_event_data` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/domain/event.py` (dòng 154–336)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U002_copy_event_data.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U002-BB-04 | Biên | delta: 0 | event.date_from = source.date_from; review_phase start=2026-05-01, end=2026-05-10, is_active=True | copy_event_data(event, source), skip_attributes=None, teams=() | review_phase copy có start=2026-05-01, end=2026-05-10, is_active=False; review_phases cũ của event bị xoá | Đúng như kết quả mong đợi | Pass |
| U002-BB-05 | Cận biên | delta: -1 ngày | event.date_from = source.date_from - 1 ngày; source có 1 room visible với availability 2026-06-10 09:00–17:00; event chưa có room | teams=() | event có 1 room mới; availability 2026-06-09 09:00–17:00 | Đúng như kết quả mong đợi | Pass |
| U002-BB-06 | Cận biên | delta: +1 ngày | event.date_from = source.date_from + 1 ngày; review_phase start=2026-05-01, end=None | copy_event_data(event, source), skip_attributes=None, teams=() | review_phase copy có start=2026-05-02, end=None, is_active=False | Đúng như kết quả mong đợi | Pass |
