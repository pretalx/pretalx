# V2-075 · `GenerateCode.save` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/models/mixins.py` (dòng 358–377)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_075_GenerateCode_save.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-075-BB-06 | Biên | Số lần `IntegrityError` = 0 (min, P1) | `code=None`, `super().save()` thành công ngay lần 1 | `obj.save()` | Thành công ở lần thử đầu tiên (`assign_code` gọi 1 lần) | Đúng như kết quả mong đợi | Pass |
| V2-075-BB-07 | Cận biên | Số lần `IntegrityError` = 1 (min+1, P2) | `code=None`, `super().save()` lỗi 1 lần rồi thành công | `obj.save()` | Thành công ở lần thử thứ 2 (`assign_code` gọi 2 lần) | Đúng như kết quả mong đợi | Pass |
| V2-075-BB-08 | Biên | Số lần `IntegrityError` = 2 (max thành công, P2) | `code=None`, `super().save()` lỗi 2 lần rồi thành công ở lần 3 (`attempt == 2`) | `obj.save()` | Thành công ở lần thử thứ 3 (`assign_code` gọi 3 lần) | Đúng như kết quả mong đợi | Pass |
| V2-075-BB-09 | Cận biên | Số lần `IntegrityError` = 3 (max+1, P3) | `code=None`, `super().save()` lỗi cả 3 lần | `obj.save()` | Ném `IntegrityError` ở lần thử thứ 3 (`assign_code` gọi 3 lần) | Đúng như kết quả mong đợi | Pass |
| V2-075-BB-10 | Biên | `len(update_fields)` = 0 (min, P2) | `code=None`, `super().save()` thành công | `obj.save(update_fields=[])` | `kwargs["update_fields"] == {"code"}` | Đúng như kết quả mong đợi | Pass |
| V2-075-BB-11 | Cận biên | `len(update_fields)` = 1 (min+1, P2) | `code=None`, `super().save()` thành công | `obj.save(update_fields=["name"])` | `kwargs["update_fields"] == {"code", "name"}` | Đúng như kết quả mong đợi | Pass |
