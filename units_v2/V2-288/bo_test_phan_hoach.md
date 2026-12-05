# V2-288 · `speaker_access_events_for_user` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/domain/queries/team.py` (dòng 9–51)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_288_speaker_access_events_for_user.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `user.is_administrator` | P1: `True` (quản trị hệ thống) → trả về `Event.objects.all()`, không truy vấn `user.teams`; P2: `False` (người dùng thường) → lọc `Event` theo quyền submission và reviewer của `user.teams.all()` và gọi `.distinct()` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-288-BB-01 | `user.is_administrator`: P1 (`True`) | Stub `Event.objects.all()` trả về `all_events_qs`, `user.teams.all` là mock | `speaker_access_events_for_user(user=admin_user)` | Trả về `all_events_qs`; không gọi `user.teams.all()` | Đúng như kết quả mong đợi | Pass |
| V2-288-BB-02 | `user.is_administrator`: P2 (`False`) | Stub `Event.objects.filter` và `user.teams.all()` | `speaker_access_events_for_user(user=normal_user)` | Gọi `user.teams.all()`, lọc nhóm submission & reviewer, gọi `Event.objects.filter(...).values("pk")` và `Event.objects.filter(...).distinct()`, trả về QuerySet kết quả | Đúng như kết quả mong đợi | Pass |
