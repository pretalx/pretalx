# V2-277 · `CRUDView.get_generic_title` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/generic.py` (dòng 500–503)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_277_CRUDView_get_generic_title.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| instance | P1: đối tượng truthy → trả về `str(instance)`; P2: `None` (mặc định) hoặc falsy → trả về `self.model._meta.object_name` | không có | không có biên số – chỉ phân hoạch |
| self.model._meta.object_name | P1: chuỗi tên model (ví dụ `"Room"`) | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-277-BB-01 | instance: P1 | `instance` có `__str__` trả về `"Main Hall"` | `CRUDView.get_generic_title(self_gia, instance=obj)` | Trả về `"Main Hall"` | Đúng như kết quả mong đợi | Pass |
| V2-277-BB-02 | instance: P2 (`None`); model: P1 | `self.model._meta.object_name = "Room"` | `CRUDView.get_generic_title(self_gia)` | Trả về `"Room"` | Đúng như kết quả mong đợi | Pass |
| V2-277-BB-03 | instance: P2 (falsy `""`); model: P1 | `self.model._meta.object_name = "Track"` | `CRUDView.get_generic_title(self_gia, instance="")` | Trả về `"Track"` | Đúng như kết quả mong đợi | Pass |
