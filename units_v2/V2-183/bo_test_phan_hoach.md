# V2-183 · `RoomView.get_generic_title` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/schedule.py` (dòng 474–482)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_183_RoomView_get_generic_title.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `instance` | P1: đối tượng truthy có `.name` → trả về tiêu đề kèm tên phòng; P2: `None` → xét `self.action` | không có | không có biên số – chỉ phân hoạch |
| `self.action` | P1: `"create"` → `"New room"`; P2: khác `"create"` (vd `"list"`, `"update"`) → `"Rooms"` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-183-BB-01 | `instance`: P1; `self.action`: P2 | `self.action="update"` | `instance=SimpleNamespace(name="Main Hall")` | `f"Room {phrases.base.quotation_open}Main Hall{phrases.base.quotation_close}"` | Đúng như kết quả mong đợi | Pass |
| V2-183-BB-02 | `instance`: P2; `self.action`: P1 | `self.action="create"` | `instance=None` | `"New room"` (`_("New room")`) | Đúng như kết quả mong đợi | Pass |
| V2-183-BB-03 | `instance`: P2; `self.action`: P2 | `self.action="list"` | `instance=None` | `"Rooms"` (`_("Rooms")`) | Đúng như kết quả mong đợi | Pass |
