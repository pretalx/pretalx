# V2-286 · `activate_event` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/domain/event.py` (dòng 452–465)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_286_activate_event.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``event` (trạng thái qua `activation_blockers`)`, ``request``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `event` (trạng thái qua `activation_blockers`) | P1: không có điều kiện chặn (`exceptions=[]`) → kích hoạt, lưu, ghi log, trả về `([], extra_messages)`; P2: có điều kiện chặn (`exceptions` không rỗng) → từ chối kích hoạt, trả về `(exceptions, [])` | không có | không có biên số – chỉ phân hoạch |
| `request` | P1: `None` (mặc định); P2: đối tượng `request` cụ thể (truyền tiếp vào `activation_blockers`) | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-286-BB-01 | `event`: P2 (bị chặn); `request`: P1 | `activation_blockers` trả về `(["err1"], ["ignored"])`, `event.is_public = False` | `activate_event(event, user=user)` | Trả về `(["err1"], [])`; `event.is_public` vẫn là `False`; không gọi `save()`, `log_action()` | Đúng như kết quả mong đợi | Pass |
| V2-286-BB-02 | `event`: P1 (hợp lệ, có `extra_messages`); `request`: P1 | `activation_blockers` trả về `([], ["plugin ok"])`, `event.is_public = False` | `activate_event(event, user=user)` | Trả về `([], ["plugin ok"])`; `event.is_public is True`; gọi `save()` và `log_action("pretalx.event.activate", person=user, orga=True, data={})` | Đúng như kết quả mong đợi | Pass |
| V2-286-BB-03 | `event`: P1 (hợp lệ); `request`: P2 | `activation_blockers` trả về `([], [])`, `event.is_public = False` | `activate_event(event, user=user, request=req)` | `activation_blockers` được gọi với `request=req`, `check=False`; trả về `([], [])`; `event.is_public is True` | Đúng như kết quả mong đợi | Pass |
