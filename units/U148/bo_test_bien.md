# U148 · `SpeakerView.get_context_data` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/agenda/views/speaker.py` (dòng 72–98)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U148_SpeakerView_get_context_data.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U148-BB-05 | Biên | số câu trả lời public: P1 (biên số câu trả lời=0) | speaker không có câu trả lời public, không avatar | GET trang speaker | context short/long/icon_answers = []; show_avatar falsy; show_sidebar falsy (0) | Đúng như kết quả mong đợi | Pass |
| U148-BB-06 | Cận biên | số câu trả lời public: P2 (cận biên số câu trả lời=1) | speaker không avatar; đúng 1 câu trả lời public variant='string', show_icon=False | GET trang speaker | short_answers=[answer]; show_sidebar truthy (1) | Đúng như kết quả mong đợi | Pass |
