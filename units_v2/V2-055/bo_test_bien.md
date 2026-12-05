# V2-055 · `FileCleanupMixin.save` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/models/mixins.py` (dòng 221–243)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_055_FileCleanupMixin_save.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-055-BB-06 | Biên | `self._file_fields` độ dài 0 (`()`) | `_state.adding=False`, `_file_fields=()` | `save()` | Gọi `super().save()`, 0 lần cleanup | Đúng như kết quả mong đợi | Pass |
| V2-055-BB-07 | Cận biên | `self._file_fields` độ dài 1 (thay đổi path) | `_file_fields=("f1",)`, `old.f1.path="/a"`, `new.f1.path="/b"` | `save()` | Gọi `_schedule_file_cleanup` đúng 1 lần cho `"f1"` | Đúng như kết quả mong đợi | Pass |
| V2-055-BB-08 | Cận biên | `self._file_fields` độ dài 2 (cả 2 thay đổi path) | `_file_fields=("f1", "f2")`, cả 2 đổi path | `save()` | Gọi `_schedule_file_cleanup` đúng 2 lần cho `"f1"` và `"f2"` | Đúng như kết quả mong đợi | Pass |
| V2-055-BB-09 | Biên | `update_fields=[]` (độ dài 0, falsy) | `_file_fields=("f1",)`, `old.f1.path="/a"`, `new.f1.path="/b"` | `save(update_fields=[])` | Không bỏ qua cleanup; gọi `_schedule_file_cleanup` cho `"f1"` | Đúng như kết quả mong đợi | Pass |
