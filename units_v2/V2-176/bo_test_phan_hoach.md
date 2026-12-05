# V2-176 · `TrackView.get_generic_title` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 721–729)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_176_TrackView_get_generic_title.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `instance` | P1: đối tượng truthy có `.name` → trả về tiêu đề kèm tên track; P2: `None` → xét `self.action` | không có | không có biên số – chỉ phân hoạch |
| `self.action` | P1: `"create"` → `"New track"`; P2: khác `"create"` (vd `"list"`, `"update"`) → `"Tracks"` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-176-BB-01 | `instance`: P1; `self.action`: P2 | `self.action="update"` | `instance=SimpleNamespace(name="Security")` | `f"{phrases.submission.track} {phrases.base.quotation_open}Security{phrases.base.quotation_close}"` | Đúng như kết quả mong đợi | Pass |
| V2-176-BB-02 | `instance`: P2; `self.action`: P1 | `self.action="create"` | `instance=None` | `"New track"` (`_("New track")`) | Đúng như kết quả mong đợi | Pass |
| V2-176-BB-03 | `instance`: P2; `self.action`: P2 | `self.action="list"` | `instance=None` | `"Tracks"` (`_("Tracks")`) | Đúng như kết quả mong đợi | Pass |
