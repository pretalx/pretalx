# U389 · `TalkSlot.frab_slug` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/schedule/models/slot.py` (dòng 233–241)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U389_TalkSlot_frab_slug.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U389-BB-03 | Biên | title: P3 / độ dài 0 | Event slug 'conf', submission pk 42 | title '日本語' | 'conf-42' (không có phần title) | Đúng như kết quả mong đợi | Pass |
| U389-BB-04 | Cận biên | độ dài 1 | Event slug 'conf', submission pk 42 | title 'A' | 'conf-42-a' | Đúng như kết quả mong đợi | Pass |
