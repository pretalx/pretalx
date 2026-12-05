# V2-305 · `WriteSessionMailForm.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/interfaces/forms/compose.py` (dòng 116–139)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_305_WriteSessionMailForm___init.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-305-BB-03 | Cận biên | `len(event.locales) = 0` (`1 - 1`, P1) | `event.locales = []`, `subject.help_text = ""` ban đầu | `WriteSessionMailForm.__init__(form, event=event)` | `subject.help_text == ""` (không gán hướng dẫn đa ngôn ngữ) | Đúng như kết quả mong đợi | Pass |
| V2-305-BB-04 | Biên | `len(event.locales) = 1` (biên ngưỡng `> 1`, P1) | `event.locales = ["en"]`, `subject.help_text = ""` ban đầu | `WriteSessionMailForm.__init__(form, event=event)` | `subject.help_text == ""` (không gán hướng dẫn đa ngôn ngữ) | Đúng như kết quả mong đợi | Pass |
| V2-305-BB-05 | Cận biên | `len(event.locales) = 2` (`1 + 1`, P2) | `event.locales = ["en", "de"]`, `subject.help_text = ""` ban đầu | `WriteSessionMailForm.__init__(form, event=event)` | `subject.help_text` được gán chuỗi hướng dẫn đa ngôn ngữ | Đúng như kết quả mong đợi | Pass |
