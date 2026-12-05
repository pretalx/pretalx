# U095 · `_scan_markdown_state` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/domain/preview.py` (dòng 27–41)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U095_scan_markdown_state.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U095-BB-06 | Biên | len 0 | - | text='', state=2 | 2 (giữ nguyên) | Đúng như kết quả mong đợi | Pass |
| U095-BB-07 | Biên | len 1: '`' từ TEXT | - | text='`', state=0 | 2 (CODE) | Đúng như kết quả mong đợi | Pass |
| U095-BB-08 | Cận biên | len 2: ']('  | - | text='](', state=0 | 1 (LINK_TARGET) | Đúng như kết quả mong đợi | Pass |
| U095-BB-09 | Cận biên | '(' ở index 0 | - | text='(', state=0 | 0 (index=0 không xét ký tự trước) | Đúng như kết quả mong đợi | Pass |
