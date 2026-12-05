# V2-107 · `copy_table_exports` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/receivers.py` (dòng 111–148)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_107_copy_table_exports.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-107-BVA-01 | Biên | `len(exports) = 0` | `source` tồn tại; `exports = []` | `copy_table_exports(sender=target, other="src", ...)` | Thoát sớm; `save()` gọi 0 lần | Đúng như kết quả mong đợi | Pass |
| V2-107-BVA-02 | Cận biên | `len(exports) = 1` | `source` tồn tại; `exports = [exp1]` | `copy_table_exports(sender=target, other="src", ...)` | Vòng lặp 1 lần; `exp1.pk is None`, `exp1.event is target`, `exp1.save()` gọi 1 lần | Đúng như kết quả mong đợi | Pass |
| V2-107-BVA-03 | Cận biên | `len(exports) = 2` | `source` tồn tại; `exports = [exp1, exp2]` | `copy_table_exports(sender=target, other="src", ...)` | Vòng lặp 2 lần; cả `exp1` và `exp2` đều có `pk=None`, `event=target` và được `save()` | Đúng như kết quả mong đợi | Pass |
