# U106 · `EventForm.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/interfaces/forms/event.py` (dòng 191–248)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U106_EventForm___init.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U106-BB-04 | Biên | fonts: 0 | get_fonts trả {} | EventForm(instance=event) | 'heading_font' và 'text_font' bị xoá khỏi fields | Đúng như kết quả mong đợi | Pass |
| U106-BB-05 | Biên | fonts: 1 | get_fonts trả {'Roboto':...} | EventForm(instance=event) | heading_font.choices == [('', 'Titillium Web (Default)'), ('Roboto','Roboto')]; text_font.choices == [('', 'Muli (Default)'), ('Roboto','Roboto')]; widget là FontSelect | Đúng như kết quả mong đợi | Pass |
| U106-BB-06 | Cận biên | fonts: 2 | get_fonts trả {'Zilla':..., 'Arial':...} | EventForm(instance=event) | choices sau phần tử mặc định được sắp xếp: [('Arial','Arial'),('Zilla','Zilla')] | Đúng như kết quả mong đợi | Pass |
