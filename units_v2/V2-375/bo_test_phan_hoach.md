# V2-375 · `Room.clean` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/models/room.py` (dòng 122–125)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_375_Room_clean.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.hidden``, ``self.pk``, ``self.is_in_use``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.hidden` | P1: `False` → hợp lệ; P2: `True` (chỉ hợp lệ khi `pk=None` hoặc `is_in_use=False`) | P3: `hidden=True` kết hợp `pk` truthy và `is_in_use=True` → `ValidationError` | `bool` không có biên |
| `self.pk` | P1: `None` (phòng mới); P2: giá trị khóa chính truthy (VD: `1`) | — | không có biên số – chỉ phân hoạch |
| `self.is_in_use` | P1: `False` (chưa dùng trong lịch); P2: `True` (đang dùng trong lịch) | — (kiểu bool) | `bool` không có biên |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-375-BB-01 | hidden: P3 (`True`); pk: P2 (`1`); is_in_use: P2 (`True`) | `super().clean` được stub | `hidden=True, pk=1, is_in_use=True` | Ném `ValidationError` chứa lỗi trường `"hidden"` bằng `ROOM_IN_USE_ERROR` | Đúng như kết quả mong đợi | Pass |
| V2-375-BB-02 | hidden: P1 (`False`); pk: P2 (`1`); is_in_use: P2 (`True`) | `super().clean` được stub | `hidden=False, pk=1, is_in_use=True` | Không lỗi, trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-375-BB-03 | hidden: P2 (`True`); pk: P1 (`None`); is_in_use: P2 (`True`) | `super().clean` được stub | `hidden=True, pk=None, is_in_use=True` | Không lỗi, trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-375-BB-04 | hidden: P2 (`True`); pk: P2 (`1`); is_in_use: P1 (`False`) | `super().clean` được stub | `hidden=True, pk=1, is_in_use=False` | Không lỗi, trả về `None` | Đúng như kết quả mong đợi | Pass |
