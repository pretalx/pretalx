# U071 · `ProfilePictureWidget.picture_options` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 700–745)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U071_ProfilePictureWidget_picture_options.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U071-BB-07 | Biên | event_count=0 | user có ảnh pk=5 không gắn speaker | widget.picture_options | other_pictures[0]['label']='' | Đúng như kết quả mong đợi | Pass |
| U071-BB-08 | Cận biên | event_count=1 | ảnh gắn 1 speaker profile của event 'PyCon' | widget.picture_options | label='PyCon' | Đúng như kết quả mong đợi | Pass |
| U071-BB-09 | Cận biên | event_count=2 | ảnh dùng ở 2 event | widget.picture_options | label='2 events' | Đúng như kết quả mong đợi | Pass |
