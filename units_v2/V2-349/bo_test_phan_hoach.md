# V2-349 · `SpeakerPasswordReset.get_object` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/speaker.py` (dòng 243–247)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_349_SpeakerPasswordReset_get_object.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``speaker.user` (của đối tượng trả về bởi `super().get_object()`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `speaker.user` (của đối tượng trả về bởi `super().get_object()`) | P1: `speaker.user` tồn tại (truthy) → trả về `speaker` | P2: `speaker.user` là `None` (falsy) → ném `Http404` | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-349-BB-01 | `speaker.user`: P1 (tồn tại) | `super().get_object()` trả về `speaker` có `user = User(pk=1)` | `view.get_object()` | Trả về đúng đối tượng `speaker` | Đúng như kết quả mong đợi | Pass |
| V2-349-BB-02 | `speaker.user`: P2 (`None`) | `super().get_object()` trả về `speaker` có `user = None` | `view.get_object()` | Ném ngoại lệ `Http404` | Đúng như kết quả mong đợi | Pass |
