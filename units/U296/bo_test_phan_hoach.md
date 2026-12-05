# U296 · `SubmissionDelete.action_text` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 337–346)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U296_SubmissionDelete_action_text.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| event.current_schedule | C1: có schedule đã release | C0: None → current_slots None | không có biên số – chỉ phân hoạch |
| số slot visible của submission trong current schedule | N≥1 → cảnh báo lịch; N=0 → delete_warning | - | 0, 1, 2 |
| kiểu current_slots | K1: QuerySet | K2: list (khi có _prefetched_current_slots) | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U296-BB-01 | current_schedule: C1; kiểu current_slots: K1 | user orga; submission ABC; schedule đã release; ABC có 1 slot visible trong current schedule (current_slots là QuerySet) | truy cập view.action_text | 'This session is part of the current schedule. All its schedule slots will also be deleted. You may want to set it to the "withdrawn" state instead.' | Đúng như kết quả mong đợi | Pass |
| U296-BB-02 | current_schedule: C1; kiểu current_slots: K2 | user orga; submission ABC; object có thuộc tính _prefetched_current_slots=[slot visible] | view.action_text | Mong đợi thông điệp schedule. Thực tế current_slots trả list → list.exists() ném AttributeError [NGHI LỖI: current_slots có 2 kiểu trả về (list/QuerySet) nhưng action_text gọi .exists()] | XFAIL (NGHI LỖI: current_slots trả list nhưng action_text gọi .exists()) | XFAIL |
| U296-BB-03 | current_schedule: C0 | user orga; submission ABC; event chưa release schedule | truy cập view.action_text | phrases.base.delete_warning | Đúng như kết quả mong đợi | Pass |
