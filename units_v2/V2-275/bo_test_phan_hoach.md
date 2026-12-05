# V2-275 · `CRUDView.get_reverse_kwargs` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/generic.py` (dòng 489–492)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_275_CRUDView_get_reverse_kwargs.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| instance | P1: đối tượng truthy có thuộc tính `self.lookup_field`; P2: `None` (mặc định) hoặc giá trị falsy | P3: đối tượng truthy thiếu thuộc tính `self.lookup_field` → `AttributeError` | không có biên số – chỉ phân hoạch |
| self.lookup_field | P1: tên trường hợp lệ dạng `str` (ví dụ `"pk"`, `"slug"`) | không có | không có biên số – chỉ phân hoạch |
| action | P1: chuỗi tên hành động bất kỳ (ví dụ `"update"`, `"list"`) | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-275-BB-01 | instance: P1; lookup_field: P1 (`"pk"`); action: P1 | `self.lookup_field = "pk"`, `instance = SimpleNamespace(pk=42)` | `CRUDView.get_reverse_kwargs(self_gia, "update", instance)` | Trả về `{"pk": 42}` | Đúng như kết quả mong đợi | Pass |
| V2-275-BB-02 | instance: P1; lookup_field: P1 (`"slug"`); action: P1 | `self.lookup_field = "slug"`, `instance = SimpleNamespace(slug="room-a")` | `CRUDView.get_reverse_kwargs(self_gia, "delete", instance)` | Trả về `{"slug": "room-a"}` | Đúng như kết quả mong đợi | Pass |
| V2-275-BB-03 | instance: P2 (`None`); lookup_field: P1; action: P1 | `self.lookup_field = "pk"` | `CRUDView.get_reverse_kwargs(self_gia, "list")` | Trả về `{}` | Đúng như kết quả mong đợi | Pass |
| V2-275-BB-04 | instance: P3; lookup_field: P1; action: P1 | `self.lookup_field = "slug"`, `instance = SimpleNamespace(pk=1)` | `CRUDView.get_reverse_kwargs(self_gia, "update", instance)` | Ném `AttributeError` | Đúng như kết quả mong đợi | Pass |
