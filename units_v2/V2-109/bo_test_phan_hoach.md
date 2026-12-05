# V2-109 · `get_event_access_user` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 121–150)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_109_get_event_access_user.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``request.event_access_user``, ``request.user.is_authenticated``, ``request.is_orga_url``, ``request.resolver_match.view_name``, ``parent_session_key` trong `request.session``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `request.event_access_user` | P1: đã cache (`User` hoặc `None`); P2: chưa cache (không có thuộc tính) | — | không có biên |
| `request.user.is_authenticated` | P1: `False`; P2: `True` | — | không có biên (bool) |
| `request.is_orga_url` | P1: `False`/không có; P2: `True` | — | không có biên (bool) |
| `request.resolver_match.view_name` | P1: ∈ `EVENT_ACCESS_VIEWS`; P2: ∉ `EVENT_ACCESS_VIEWS` hoặc `None` | — | không có biên |
| `parent_session_key` trong `request.session` | P1: không có (`None`); P2: có key, phiên cha hợp lệ & user đã xác thực; P3: có key, user chưa xác thực; P4: có key, phiên cha ném ngoại lệ (hết hạn/lỗi) | — | không có biên |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-109-BB-01 | `event_access_user`: P1 (đã cache `User` / `None`) | `request.event_access_user = cached_user` (và trường hợp `None`) | `get_event_access_user(request)` | Trả về đúng giá trị đã cache, không truy cập `session` | Đúng như kết quả mong đợi | Pass |
| V2-109-BB-02 | `event_access_user`: P2; `user.is_authenticated`: P2 (`True`) | `request.user.is_authenticated = True` | `get_event_access_user(request)` | Trả về `None` và gán `request.event_access_user = None` | Đúng như kết quả mong đợi | Pass |
| V2-109-BB-03 | `event_access_user`: P2; `is_orga_url`: P2 (`True`) | `is_authenticated=False`, `is_orga_url=True`, `view_name` hợp lệ, có session key | `get_event_access_user(request)` | Trả về `None` và cache `None` | Đúng như kết quả mong đợi | Pass |
| V2-109-BB-04 | `event_access_user`: P2; `view_name`: P2 (∉ `EVENT_ACCESS_VIEWS`) | `view_name="cfp:start"` | `get_event_access_user(request)` | Trả về `None` và cache `None` | Đúng như kết quả mong đợi | Pass |
| V2-109-BB-05 | `event_access_user`: P2; `parent_session_key`: P1 (`None`) | `view_name="agenda:schedule"`, session không có khóa `pretalx_event_access_<pk>` | `get_event_access_user(request)` | Trả về `None` và cache `None` | Đúng như kết quả mong đợi | Pass |
| V2-109-BB-06 | `event_access_user`: P2; `parent_session_key`: P2 (hợp lệ, user `is_authenticated=True`) | `SessionStore(key).load()` trả về data, `get_user` trả về `parent_user`, `assert_session_not_expired` không lỗi | `get_event_access_user(request)` | Trả về `parent_user` và gán `request.event_access_user = parent_user` | Đúng như kết quả mong đợi | Pass |
| V2-109-BB-07 | `event_access_user`: P2; `parent_session_key`: P3 (user `is_authenticated=False`) | `get_user` trả về anonymous user (`is_authenticated=False`) | `get_event_access_user(request)` | Trả về `None` và cache `None` | Đúng như kết quả mong đợi | Pass |
| V2-109-BB-08 | `event_access_user`: P2; `parent_session_key`: P4 (phiên hết hạn / ném Exception) | `assert_session_not_expired` ném `RuntimeError("expired")` | `get_event_access_user(request)` | Bắt ngoại lệ, trả về `None` và cache `None` | Đúng như kết quả mong đợi | Pass |
