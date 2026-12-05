# U016 · `TablePreferencesForm.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/forms/tables.py` (dòng 25–90)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U016_TablePreferencesForm___init.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U016-BB-07 | Biên | ordering: 0 | - | ordering=[] | sort_levels=[] | Đúng như kết quả mong đợi | Pass |
| U016-BB-08 | Biên | ordering: 5 | 6 cột orderable | ordering=['a','b','c','d','e'] | 5 mức | Đúng như kết quả mong đợi | Pass |
| U016-BB-09 | Cận biên | ordering: 1 | - | ordering=['state'] | sort_levels=[{'column':'state','direction':'asc',...}] | Đúng như kết quả mong đợi | Pass |
| U016-BB-10 | Cận biên | ordering: 4 | 6 cột orderable a..f | ordering=['a','b','c','-d'] | 4 mức, mức d direction='desc' | Đúng như kết quả mong đợi | Pass |
| U016-BB-11 | Cận biên | ordering: 6 | 6 cột orderable | ordering=['a','b','c','d','e','f'] | chỉ 5 mức đầu (MAX_SORT_LEVELS) | Đúng như kết quả mong đợi | Pass |
