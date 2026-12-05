# V2-129 · `TalkView.get_context_data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/agenda/views/talk.py` (dòng 110–125)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_129_TalkView_get_context_data.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.request.event.current_schedule` / `wip_schedule` | P1: `current_schedule` khác `None` (dùng `current_schedule`); P2: `current_schedule` là `None` (fallback sang `wip_schedule`) | Không áp dụng | không có biên số – chỉ phân hoạch |
| `self.request.user.has_perm("schedule.view_schedule", schedule)` | P1: `True` (có quyền xem lịch); P2: `False` (không có quyền xem lịch → trả về sớm) | Không áp dụng | không có biên số – chỉ phân hoạch |
| `self.scheduling_information_visible` | P1: `True` (gọi `get_slot_context` và gộp vào `ctx`); P2: `False` (không gọi `get_slot_context`) | Không áp dụng | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-129-BB-01 | `current_schedule`: P1; `has_perm`: P2 | `current_schedule` tồn tại, `has_perm` trả về `False` | `view.get_context_data(extra=1)` | `ctx` có `speakers` và `extra=1`, không có key `talk_slots`, không gọi `get_slot_context` | Đúng như kết quả mong đợi | Pass |
| V2-129-BB-02 | `current_schedule`: P1; `has_perm`: P1; `scheduling_information_visible`: P2 | `current_schedule` tồn tại, `has_perm=True`, `scheduling_information_visible=False` | `view.get_context_data()` | `ctx` có `speakers` và `talk_slots` từ `current_schedule`, không gọi `get_slot_context` | Đúng như kết quả mong đợi | Pass |
| V2-129-BB-03 | `current_schedule`: P1; `has_perm`: P1; `scheduling_information_visible`: P1 | `current_schedule` tồn tại, `has_perm=True`, `scheduling_information_visible=True` | `view.get_context_data()` | `ctx` có `speakers`, `talk_slots` và các key trả về từ `get_slot_context(list(talk_slots))` | Đúng như kết quả mong đợi | Pass |
| V2-129-BB-04 | `current_schedule`: P2 (`None`, dùng `wip_schedule`); `has_perm`: P1; `scheduling_information_visible`: P1 | `current_schedule=None`, `wip_schedule` tồn tại, `has_perm=True`, `scheduling_information_visible=True` | `view.get_context_data()` | Kiểm tra quyền và truy vấn `talks` trên `wip_schedule`, gộp kết quả `get_slot_context` vào `ctx` | Đúng như kết quả mong đợi | Pass |
