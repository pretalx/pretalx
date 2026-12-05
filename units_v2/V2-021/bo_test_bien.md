# U140 · `post_create_event` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/domain/event.py` (dòng 54–84)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U140_post_create_event.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U140-BB-05 | Biên | display_settings: P3 / 0 khoá truthy | event.display_settings ban đầu = X | display_settings={'header_pattern':'','imprint_url':None} | display_settings giữ nguyên X; không gọi event.save(update_fields=['display_settings']) | Đúng như kết quả mong đợi | Pass |
| U140-BB-06 | Cận biên | display_settings: 1 khoá truthy | event.display_settings ban đầu = {'header_pattern':''} | display_settings={'header_pattern':'topo','imprint_url':None} | event.display_settings['header_pattern']=='topo'; event.save(update_fields=['display_settings']) gọi đúng 1 lần | Đúng như kết quả mong đợi | Pass |
