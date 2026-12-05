# V2-174 · `SpeakerTable.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/tables/speaker.py` (dòng 265–272)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_174_SpeakerTable___init.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `has_arrived_permission` | P1: `None` → gọi `self.has_event_permission("mark_arrived")`; P2: `True` → gán trực tiếp, không gọi `has_event_permission`; P3: `False` → gán trực tiếp `False`, không gọi `has_event_permission` | không có | không có biên số – chỉ phân hoạch |
| `self.has_update_permission` | P1: `True` → giữ nguyên `list(self.exclude)`; P2: `False` → cộng thêm `list(self.sensitive_columns)` vào `self.exclude` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-174-BB-01 | `has_arrived_permission`: P1; `has_update_permission`: P1 | `exclude=("a",)`, `sensitive_columns=("email",)`, `has_event_permission("mark_arrived") -> True` | `SpeakerTable(has_arrived_permission=None)` | `self.has_arrived_permission is True`, `self.exclude == ["a"]`, đã gọi `has_event_permission("mark_arrived")` | Đúng như kết quả mong đợi | Pass |
| V2-174-BB-02 | `has_arrived_permission`: P2; `has_update_permission`: P2 | `exclude=("a",)`, `sensitive_columns=("email", "phone")`, `has_update_permission=False` | `SpeakerTable(has_arrived_permission=True)` | `self.has_arrived_permission is True`, không gọi `has_event_permission`, `self.exclude == ["a", "email", "phone"]` | Đúng như kết quả mong đợi | Pass |
| V2-174-BB-03 | `has_arrived_permission`: P3; `has_update_permission`: P1 | `exclude=()`, `sensitive_columns=("email",)`, `has_update_permission=True` | `SpeakerTable(has_arrived_permission=False)` | `self.has_arrived_permission is False`, không gọi `has_event_permission`, `self.exclude == []` | Đúng như kết quả mong đợi | Pass |
| V2-174-BB-04 | `has_arrived_permission`: P1; `has_update_permission`: P2 | `exclude=["x"]`, `sensitive_columns=("email",)`, `has_event_permission("mark_arrived") -> False`, `has_update_permission=False` | `SpeakerTable()` | `self.has_arrived_permission is False`, đã gọi `has_event_permission("mark_arrived")`, `self.exclude == ["x", "email"]` | Đúng như kết quả mong đợi | Pass |
