# U044 · `ProfilePictureWidget.get_context` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 747–786)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U044_ProfilePictureWidget_get_context.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| attrs | P1: None; P2: dict có 'id'; P3: dict không có 'id' | - | không có biên số – chỉ phân hoạch |
| value | P1: dict có action; P2: không phải dict | - | không có biên số – chỉ phân hoạch |
| Input [self, name, value, attrs] → action | P1: None/''/'keep'/'upload'; P2: 'remove'; P3: 'select_<pk>' khớp ảnh; P4: 'select_<pk>' không khớp; P5: chuỗi khác | - | không có biên số – chỉ phân hoạch |
| Input [self, name, value, attrs] → stored_filename | P1: None; P2: có | - | không có biên số – chỉ phân hoạch |
| is_required | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U044-BB-01 | attrs: P1; value: P2; action: P1; stored_filename: P1; is_required: P2 | picture_options: current có (pk=3), other=[pk3,pk5] | get_context('pic', None, None) | widget_id='pic', action='keep', stored_filename=None, can_remove=True (is_required False) | Đúng như kết quả mong đợi | Pass |
| U044-BB-02 | attrs: P2; value: P1; action: P1; stored_filename: P2 | is_required=False; stored_filename='tmp.png'; picture_options: current pk=3 | get_context('pic', {'action':'keep'}, {'id':'id_pic'}) | widget_id='id_pic'; action='upload'; stored_filename='tmp.png'; can_remove=True | Đúng như kết quả mong đợi | Pass |
| U044-BB-03 | attrs: P3; value: P1; action: P2; is_required: P2 | is_required=False; stored_filename=None; picture_options: current pk=3 | get_context('pic', {'action':'remove'}, {'class':'x'}) | widget_id='pic' (attrs không có id); action='remove'; current_picture=None; can_remove=False | Đúng như kết quả mong đợi | Pass |
| U044-BB-04 | action: P3 | other_pictures gồm pk=5 | value={'action':'select_5'} | current_picture={'pk':5,'url':..,'thumbnail_url':..}; other_pictures pk5 is_current=True, pk3 is_current=False | Đúng như kết quả mong đợi | Pass |
| U044-BB-05 | action: P4 | - | value={'action':'select_99'} | picture_options không đổi; action='select_99' | Đúng như kết quả mong đợi | Pass |
| U044-BB-06 | action: P5 | - | value={'action':'foo'} | action='foo', picture_options không đổi, không lỗi | Đúng như kết quả mong đợi | Pass |
| U044-BB-07 | is_required: P1 | is_required=True, current có | value=None | can_remove=False | Đúng như kết quả mong đợi | Pass |
