# V2-236 · `url_info` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/context_processors.py` (dòng 25–36)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_236_url_info.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``request.resolver_match``, ``request.user.is_anonymous``, ``request.path_info` (khi qua điều kiện `if`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``request.resolver_match``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `request.resolver_match` | P1: khác `None` và `namespaces` có `"orga"` hoặc `"plugins"`; P2: khác `None` và `namespaces` không giao `{"orga", "plugins"}`; P3: `None` | không có | số phần tử `namespaces` giao `{"orga", "plugins"}`: 0 (biên) vs 1 (cận biên) |
| `request.user.is_anonymous` | P1: `False` (đã đăng nhập); P2: `True` (ẩn danh) | không có | không có biên số – kiểu bool |
| `request.path_info` (khi qua điều kiện `if`) | P1: đường dẫn resolve được → `{"url_name": <tên>}`; P2: đường dẫn gây `Http404` → `{"url_name": ""}` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-236-BB-01 | `resolver_match`: P1 (`orga`); `is_anonymous`: P1; `path_info`: P1 | `resolve` trả về `url_name="event.dashboard"` | `url_info(request)` | `{"url_name": "event.dashboard"}` | Đúng như kết quả mong đợi | Pass |
| V2-236-BB-02 | `resolver_match`: P1 (`plugins`); `is_anonymous`: P1; `path_info`: P2 | `resolve` ném `Http404` | `url_info(request)` | `{"url_name": ""}` | Đúng như kết quả mong đợi | Pass |
| V2-236-BB-03 | `resolver_match`: P2 (`cfp`); `is_anonymous`: P1 | `namespaces=["cfp"]` | `url_info(request)` | `{}` | Đúng như kết quả mong đợi | Pass |
| V2-236-BB-04 | `resolver_match`: P3 (`None`); `is_anonymous`: P1 | `resolver_match=None` | `url_info(request)` | `{}` | Đúng như kết quả mong đợi | Pass |
| V2-236-BB-05 | `resolver_match`: P1 (`orga`); `is_anonymous`: P2 (`True`) | `user.is_anonymous=True` | `url_info(request)` | `{}` | Đúng như kết quả mong đợi | Pass |
