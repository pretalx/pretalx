# U274 · `generate_script_tag` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/templatetags/vite.py` (dòng 27–33)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U274_generate_script_tag.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U274-BB-03 | Biên | attrs: số thuộc tính 0 | VITE_DEV_MODE=False, STATIC_URL='/static/' | path='js/app.js', attrs={} | Trả về '<script  src="/static/js/app.js"></script>' (2 khoảng trắng) | Đúng như kết quả mong đợi | Pass |
| U274-BB-04 | Cận biên | settings.VITE_DEV_MODE: P2; attrs: P2 / số thuộc tính 1; path: P1 | như trên | path='js/app.js', attrs={'type':'module'} | '<script type="module" src="/static/js/app.js"></script>' | Đúng như kết quả mong đợi | Pass |
| U274-BB-05 | Cận biên | attrs: số thuộc tính 2 | như trên | path='js/app.js', attrs={'type':'module','crossorigin':'anonymous'} | '<script type="module" crossorigin="anonymous" src="/static/js/app.js"></script>' | Đúng như kết quả mong đợi | Pass |
