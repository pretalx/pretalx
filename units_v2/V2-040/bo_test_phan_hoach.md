# V2-040 · `User.get_events_with_any_permission` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/models/user.py` (dòng 289–311)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_040_User_get_events_with_any_permission.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.teams` (khi đã prefetch `"teams"`)`, ``self.is_administrator``, ``"teams"` trong `self._prefetched_objects_cache``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.teams` (khi đã prefetch `"teams"`)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.is_administrator` | P1: `True` (trả về `Event.objects.all()`); P2: `False` | — | không có biên số (bool) |
| `"teams"` trong `self._prefetched_objects_cache` | P1: có `"teams"` (duyệt trong bộ nhớ); P2: không có `"teams"` (truy vấn DB `Event.objects.filter(...)`) | — | không có biên số |
| `self.teams` (khi đã prefetch `"teams"`) | P1: rỗng; P2: chứa team `all_events=True`; P3: chứa team `all_events=False`; P4: hỗn hợp có event trùng `pk` (khử trùng lặp) | — | số team: `0`, `1`; số event mỗi team: `0`, `1` |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-040-BB-01 | `is_administrator`: P1 | `self.is_administrator = True` | `get_events_with_any_permission()` | Trả về kết quả của `Event.objects.all()` | Đúng như kết quả mong đợi | Pass |
| V2-040-BB-02 | `is_administrator`: P2; prefetch: P2 | Không có `_prefetched_objects_cache` | `get_events_with_any_permission()` | Trả về kết quả của `Event.objects.filter(Q(...) \| Q(...))` | Đúng như kết quả mong đợi | Pass |
| V2-040-BB-03 | `is_administrator`: P2; prefetch: P1; `teams`: P1 | `_prefetched_objects_cache = {"teams": []}`, `teams = []` | `get_events_with_any_permission()` | `list(result) == []` | Đúng như kết quả mong đợi | Pass |
| V2-040-BB-04 | `is_administrator`: P2; prefetch: P1; `teams`: P2 | 1 team `all_events=True` với `organiser.events = [ev1, ev2]` | `get_events_with_any_permission()` | `list(result) == [ev1, ev2]` | Đúng như kết quả mong đợi | Pass |
| V2-040-BB-05 | `is_administrator`: P2; prefetch: P1; `teams`: P3 | 1 team `all_events=False` với `limit_events = [ev3]` | `get_events_with_any_permission()` | `list(result) == [ev3]` | Đúng như kết quả mong đợi | Pass |
| V2-040-BB-06 | `is_administrator`: P2; prefetch: P1; `teams`: P4 | 2 team: `all_events=True` (`[ev1]`) và `all_events=False` (`[ev1, ev2]`) | `get_events_with_any_permission()` | Khử trùng lặp theo `pk`, trả về `[ev1, ev2]` | Đúng như kết quả mong đợi | Pass |
