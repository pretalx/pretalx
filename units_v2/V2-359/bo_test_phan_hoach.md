# V2-359 · `submitters_for_event` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/domain/queries/profile.py` (dòng 81–99)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_359_submitters_for_event.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``event``, ``include_bare``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `event` | P1: đối tượng `Event` có `submissions.all()` | P2: `None` (không có `submissions`) → `AttributeError` | không có biên số – chỉ phân hoạch |
| `include_bare` | P1: `False` (mặc định) → chỉ lọc `Q(submissions__in=...)`; P2: `True` → gộp thêm `Q(submissions__isnull=True, origin__in=(ORGA, IMPORT))` | không có | không có biên số – chỉ phân hoạch (`bool`) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-359-BB-01 | `event`: P1; `include_bare`: P1 | `SpeakerProfile.objects.filter` được stub trả về fake queryset ghi nhận chuỗi gọi | `submitters_for_event(event)` (`include_bare=False`) | `filter` nhận `Q(submissions__in=subs)` và `event=event`; gọi `select_related("event", "user", "profile_picture")`, `order_by("id")`, `distinct()` | Đúng như kết quả mong đợi | Pass |
| V2-359-BB-02 | `event`: P1; `include_bare`: P2 | `SpeakerProfile.objects.filter` được stub | `submitters_for_event(event, include_bare=True)` | `filter` nhận `Q(submissions__in=subs) \| Q(submissions__isnull=True, origin__in=(ORGA, IMPORT))` và `event=event`; gọi đầy đủ `select_related`, `order_by("id")`, `distinct()` | Đúng như kết quả mong đợi | Pass |
| V2-359-BB-03 | `event`: P2 | Không cần stub | `submitters_for_event(None)` | Ném `AttributeError` | Đúng như kết quả mong đợi | Pass |
