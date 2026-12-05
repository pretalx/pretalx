# V2-112 · `Event.named_plugin_locales` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/models/event.py` (dòng 514–524)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_112_Event_named_plugin_locales.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-112-BVA-01 | Biên | `len(receivers) = 0` | `register_locales.send` trả về `[]` | `Event.named_plugin_locales.func(ev)` | Vòng ngoài 0 lần; trả về `{}` | Đúng như kết quả mong đợi | Pass |
| V2-112-BVA-02 | Cận biên | `len(receivers) = 1`, `len(locales) = 0` | `[(r1, [])]` | `Event.named_plugin_locales.func(ev)` | Vòng ngoài 1 lần, vòng trong 0 lần; trả về `{}` | Đúng như kết quả mong đợi | Pass |
| V2-112-BVA-03 | Cận biên | `len(receivers) = 1`, `len(locales) = 1` | `[(r1, [("tlh", "Klingon")])]` | `Event.named_plugin_locales.func(ev)` | Trả về `{"tlh": "Klingon"}` | Đúng như kết quả mong đợi | Pass |
| V2-112-BVA-04 | Cận biên | `len(receivers) = 2`, mỗi receiver có `2` phần tử | `[(r1, [("a", "A"), "zz"]), (r2, [("b", "B"), "yy"])]` | `Event.named_plugin_locales.func(ev)` | Trả về `{"a": "A", "zz": "zz", "b": "B", "yy": "yy"}` | Đúng như kết quả mong đợi | Pass |
