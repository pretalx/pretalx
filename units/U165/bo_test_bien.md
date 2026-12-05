# U165 · `custom_domain_points_to_site` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/validators/event.py` (dòng 114–146)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U165_custom_domain_points_to_site.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U165-BB-09 | Biên | khớp: P2 / giao = 1 | _resolve_host(SITE_HOST)=('a',{'1.2.3.4','5.6.7.8'}) | custom_resolution=('b',{'1.2.3.4'}) | True | Đúng như kết quả mong đợi | Pass |
| U165-BB-10 | Cận biên | khớp: P3 / giao = 0 (ngay dưới biên 1) | _resolve_host(SITE_HOST)=('a',{'5.6.7.8'}) | custom_resolution=('b',{'1.2.3.4'}) | False | Đúng như kết quả mong đợi | Pass |
