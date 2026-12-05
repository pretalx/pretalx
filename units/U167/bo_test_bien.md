# U167 · `AddSpeakerForm.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/forms/submission.py` (dòng 96–133)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U167_AddSpeakerForm___init.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U167-BB-06 | Biên | named_locales: 2 (min) | named_locales 2 ngôn ngữ | AddSpeakerForm(event=demo) | 'locale' có trong fields, choices 2 mục | Đúng như kết quả mong đợi | Pass |
| U167-BB-07 | Cận biên | named_locales: 1 (min-1) | named_locales=[('en','English')] | AddSpeakerForm(event=demo) | 'locale' bị bỏ khỏi fields | Đúng như kết quả mong đợi | Pass |
| U167-BB-08 | Cận biên | named_locales: 3 (min+1) | named_locales en/de/fr | AddSpeakerForm(event=demo) | 'locale' có trong fields, choices 3 mục | Đúng như kết quả mong đợi | Pass |
