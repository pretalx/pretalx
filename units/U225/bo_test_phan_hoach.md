# U225 · `ScheduleMixin.get_object` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/agenda/views/schedule.py` (dòng 59–72)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U225_ScheduleMixin_get_object.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.version | P1: None/''; P2: version tồn tại (không phân biệt hoa thường); P3: version không tồn tại | - | không có biên số – chỉ phân hoạch |
| event.current_schedule | P1: có | P2: None | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U225-BB-01 | self.version: P1; event.current_schedule: P1 | event có current_schedule v2 | self.version=None | Trả về current_schedule (v2), schedule.event is request.event | Đúng như kết quả mong đợi | Pass |
| U225-BB-02 | self.version: P2; event.current_schedule: P1 | event có schedules v1, v2 (current v2) | self.version='V1' | Trả về schedule v1 (khớp iexact), .event gán = request.event | Đúng như kết quả mong đợi | Pass |
| U225-BB-03 | self.version: P3; event.current_schedule: P2 | event chưa release schedule nào (current_schedule None) | self.version='nope' | Không tìm thấy version, fallback current_schedule None → trả về None | Đúng như kết quả mong đợi | Pass |
