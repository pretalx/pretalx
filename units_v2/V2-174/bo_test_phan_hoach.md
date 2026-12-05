# V2-174 · `SpeakerTable.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/tables/speaker.py` (dòng 265–272)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_174_SpeakerTable___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``has_arrived_permission``, ``self.has_update_permission``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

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
