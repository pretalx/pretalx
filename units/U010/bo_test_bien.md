# U010 · `change_row` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/templatetags/history.py` (dòng 64–141)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U010_change_row.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U010-BB-09 | Biên | nhánh hiển thị: P9; số ngôn ngữ (P6): P2 / 0 ngôn ngữ | request.event=E | field='title', change={'old':{},'new':{}} | Mong đợi trả row rỗng hoặc row thường; thực tế IndexError tại rows[0] [NGHI LỖI: không xử lý dict rỗng hai phía] | XFAIL (NGHI LỖI: change_row IndexError khi old/new đều là dict rỗng) | XFAIL |
| U010-BB-10 | Cận biên | số ngôn ngữ (P6): 1 ngôn ngữ (P1) | event.locale='en' | change={'old':'Hi','new':{'de':'Hallo'}} | old được bọc {'de':'Hi'}; 1 row language='de', label ở row đầu, rowspan=1, diff_data=render_diff('Hi','Hallo') | Đúng như kết quả mong đợi | Pass |
| U010-BB-11 | Cận biên | số ngôn ngữ (P6): 2 ngôn ngữ (P1) | event.locale='en' | change={'old':'Hi','new':{'en':'Hello','de':'Hallo'}} | old bọc {'en':'Hi'}; 2 rows ('en','de' theo thứ tự set); rows[0]['label']==label, rowspan=2 | Đúng như kết quả mong đợi | Pass |
