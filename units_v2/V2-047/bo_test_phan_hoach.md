# V2-047 · `EventAuth.post` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/views/auth.py` (dòng 145–181)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_047_EventAuth_post.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``request.POST["session"]` & dữ liệu `SessionStore``, ``request.POST["target"]``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `request.POST["session"]` & dữ liệu `SessionStore` | P1: session hợp lệ, `parent` hợp lệ và chứa `child_session_<pk>` | P2: `store.load()` ném `SuspiciousOperation`/`KeyError`; P3: `sparent.load()` ném `SuspiciousOperation`/`KeyError`; P4: `parentdata` thiếu `child_session_<pk>` → `PermissionDenied` | không có biên số – chỉ phân hoạch |
| `request.POST["target"]` | P1: thiếu / rỗng → `urls.base`; P2: `"cfp"` → `cfp.urls.public`; P3: `"schedule"` → `urls.schedule`; P4: `"wip_schedule"` → `wip_schedule.urls.public`; P5: giá trị khác → `urls.base` | — | không có biên (`Enum`-like) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-047-BB-01 | session: P1; target: P1 | Session và parent session hợp lệ | `POST={"session": "s_ok"}` (không có `target`) | Ghi `request.session[key] = "p_ok"`, redirect tới `urls.base` (302) | Đúng như kết quả mong đợi | Pass |
| V2-047-BB-02 | session: P1; target: P2 | Session và parent session hợp lệ | `POST={"session": "s_ok", "target": "cfp"}` | Redirect tới `cfp.urls.public` (302) | Đúng như kết quả mong đợi | Pass |
| V2-047-BB-03 | session: P1; target: P3 | Session và parent session hợp lệ | `POST={"session": "s_ok", "target": "schedule"}` | Redirect tới `urls.schedule` (302) | Đúng như kết quả mong đợi | Pass |
| V2-047-BB-04 | session: P1; target: P4 | Session và parent session hợp lệ | `POST={"session": "s_ok", "target": "wip_schedule"}` | Redirect tới `wip_schedule.urls.public` (302) | Đúng như kết quả mong đợi | Pass |
| V2-047-BB-05 | session: P1; target: P5 | Session và parent session hợp lệ | `POST={"session": "s_ok", "target": "other"}` | Redirect tới `urls.base` (302) | Đúng như kết quả mong đợi | Pass |
| V2-047-BB-06 | session: P2 | `store.load()` ném `SuspiciousOperation` | `POST={"session": "s_bad"}` | Ném `PermissionDenied` | Đúng như kết quả mong đợi | Pass |
| V2-047-BB-07 | session: P3 | `sparent.load()` ném `KeyError` | `POST={"session": "s_bad_parent"}` | Ném `PermissionDenied` | Đúng như kết quả mong đợi | Pass |
| V2-047-BB-08 | session: P4 | `parentdata` thiếu `child_session_<pk>` | `POST={"session": "s_no_child"}` | Ném `PermissionDenied` | Đúng như kết quả mong đợi | Pass |
