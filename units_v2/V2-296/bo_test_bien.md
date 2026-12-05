# V2-296 · `clean_cached_files` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/receivers.py` (dòng 31–37)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_296_clean_cached_files.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-296-BB-03 | Biên | số `CachedFile` hết hạn = 0 | `CachedFile.objects.filter(expires__lt=fixed_now)` trả về `[]` | `clean_cached_files(sender=None)` | Không gọi `delete()`, trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-296-BB-04 | Cận biên | số `CachedFile` hết hạn = 1 | `CachedFile.objects.filter(expires__lt=fixed_now)` trả về `[cf1]` | `clean_cached_files(sender=None)` | Gọi `cf1.delete()` đúng 1 lần, trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-296-BB-05 | Cận biên | số `CachedFile` hết hạn = 2 | `CachedFile.objects.filter(expires__lt=fixed_now)` trả về `[cf1, cf2]` | `clean_cached_files(sender=None)` | Gọi `cf1.delete()` và `cf2.delete()` mỗi cái 1 lần, trả về `None` | Đúng như kết quả mong đợi | Pass |
