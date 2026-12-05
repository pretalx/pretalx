# U334 · `TableSerializer.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/export.py` (dòng 47–49)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U334_TableSerializer___init.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U334-BB-04 | Biên | locales: 1 | JSONSerializer, event.locales=['en'] | options=None | options={} | Đúng như kết quả mong đợi | Pass |
| U334-BB-05 | Cận biên | locales: 2 | JSONSerializer, locales ['en','de'] | options=None | options={'locale':'__all__'} | Đúng như kết quả mong đợi | Pass |
