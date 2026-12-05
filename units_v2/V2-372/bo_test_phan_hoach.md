# V2-372 · `update_unreleased_schedule_changes` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/domain/changes.py` (dòng 346–351)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_372_update_unreleased_schedule_changes.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``event``, ``value``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `event` | P1: đối tượng `event` hợp lệ (có `wip_schedule`, `cache.set`) | P2: `event=None` → `AttributeError` | không có biên số – chỉ phân hoạch |
| `value` | P1: `None` (mặc định) → xóa cache cũ, tính lại qua `_get_boolean_changes` và lưu cache; P2: `True` / `False` (khác `None`) → lưu thẳng vào cache, không tính lại | — | `bool` / `None` không có biên |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-372-BB-01 | event: P1; value: P1 (`None`) | Stub `invalidate_cached_schedule_changes` và `_get_boolean_changes` trả về `True` | `update_unreleased_schedule_changes(event, value=None)` | Gọi `invalidate_cached_schedule_changes(event.wip_schedule)`, `_get_boolean_changes(event.wip_schedule)` và `event.cache.set("has_unreleased_schedule_changes", True, 86400)` | Đúng như kết quả mong đợi | Pass |
| V2-372-BB-02 | event: P1; value: P2 (`True`) | Stub `invalidate_cached_schedule_changes` và `_get_boolean_changes` | `update_unreleased_schedule_changes(event, value=True)` | Không gọi 2 hàm tính lại; gọi `event.cache.set("has_unreleased_schedule_changes", True, 86400)` | Đúng như kết quả mong đợi | Pass |
| V2-372-BB-03 | event: P1; value: P2 (`False`) | Stub `invalidate_cached_schedule_changes` và `_get_boolean_changes` | `update_unreleased_schedule_changes(event, value=False)` | Không gọi 2 hàm tính lại (lưu ý `False is not None`); gọi `event.cache.set("has_unreleased_schedule_changes", False, 86400)` | Đúng như kết quả mong đợi | Pass |
| V2-372-BB-04 | event: P2 (`None`); value: P2 (`True`) | — | `update_unreleased_schedule_changes(None, value=True)` | Ném `AttributeError` | Đúng như kết quả mong đợi | Pass |
