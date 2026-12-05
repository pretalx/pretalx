# V2-180 · `TeamView.get_generic_title` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/organiser.py` (dòng 90–98)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_180_TeamView_get_generic_title.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `instance` | P1: đối tượng truthy có `.name` → trả về tiêu đề kèm tên team; P2: `None` → xét `self.action` | không có | không có biên số – chỉ phân hoạch |
| `self.action` | P1: `"create"` → `"New team"`; P2: khác `"create"` (vd `"list"`, `"update"`) → `"Teams"` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-180-BB-01 | `instance`: P1; `self.action`: P2 | `self.action="update"` | `instance=SimpleNamespace(name="Reviewers")` | `f"{phrases.orga.team} {phrases.base.quotation_open}Reviewers{phrases.base.quotation_close}"` | Đúng như kết quả mong đợi | Pass |
| V2-180-BB-02 | `instance`: P2; `self.action`: P1 | `self.action="create"` | `instance=None` | `"New team"` (`_("New team")`) | Đúng như kết quả mong đợi | Pass |
| V2-180-BB-03 | `instance`: P2; `self.action`: P2 | `self.action="list"` | `instance=None` | `"Teams"` (`_("Teams")`) | Đúng như kết quả mong đợi | Pass |
