# U184 · `TableExportForm._get_ordering` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/forms/exports.py` (dòng 163–170)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U184_TableExportForm__get_ordering.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U184-BB-09 | Biên | data: 0 phần tử | bound, data là QueryDict mutable với setlist('ordering', []) | ordering=[] | [] | Đúng như kết quả mong đợi | Pass |
| U184-BB-10 | Biên | data: 5 phần tử | bound, table có 6 cột sortable a..f | ordering=['a','b','c','d','e'] | trả về đủ 5 phần tử | Đúng như kết quả mong đợi | Pass |
| U184-BB-11 | Cận biên | data: 1 phần tử | bound | ordering=['state'] | ['state'] | Đúng như kết quả mong đợi | Pass |
| U184-BB-12 | Cận biên | data: 6 phần tử | bound, 6 cột sortable | ordering=['a','b','c','d','e','f'] | kỳ vọng tối đa MAX_SORT_LEVELS=5; thực tế resolve_ordering không cắt khi saved=None -> trả 6 [NGHI LỖI: không giới hạn MAX_SORT_LEVELS khi không có saved ordering] | XFAIL (NGHI LỖI: không giới hạn MAX_SORT_LEVELS khi không có saved ordering) | XFAIL |
