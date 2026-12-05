# V2-397 · `is_speaker` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/rules.py` (dòng 67–71)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_397_is_speaker.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``obj``, ``user``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``obj``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `user` | P1: ẩn danh (`is_anonymous=True`); P2: đã đăng nhập (`is_anonymous=False`) có `pk` khớp speaker; P3: đã đăng nhập (`is_anonymous=False`) có `pk` không khớp speaker nào | | không có biên số – chỉ phân hoạch |
| `obj` | P1: `None` (hoặc `obj.submission=None`); P2: chưa lưu (`_state.adding=True`); P3: submission đã lưu (`_state.adding=False`); P4: đối tượng bọc có `.submission` đã lưu | | số phần tử của `obj.speakers.all()`: `0`, `1`, `2` (biên vòng lặp `any(...)`) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-397-BB-01 | `obj`: P1; `user`: P2 | — | `user(pk=1, is_anonymous=False)`, `obj=None` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-397-BB-02 | `obj`: P2; `user`: P2 | `obj._state.adding=True` | `user(pk=1, is_anonymous=False)`, `obj` chưa lưu | `False` | Đúng như kết quả mong đợi | Pass |
| V2-397-BB-03 | `obj`: P3; `user`: P1 | `obj._state.adding=False`, `speakers=[user_id=1]` | `user(pk=1, is_anonymous=True)`, `obj` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-397-BB-04 | `obj`: P3; `user`: P2 | `obj._state.adding=False`, `speakers=[user_id=1, user_id=2]` | `user(pk=1, is_anonymous=False)`, `obj` | `True` | Đúng như kết quả mong đợi | Pass |
| V2-397-BB-05 | `obj`: P3; `user`: P3 | `obj._state.adding=False`, `speakers=[user_id=2]` | `user(pk=1, is_anonymous=False)`, `obj` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-397-BB-06 | `obj`: P4; `user`: P2 | `wrapper.submission` đã lưu, `speakers=[user_id=7]` | `user(pk=7, is_anonymous=False)`, `wrapper` | `True` | Đúng như kết quả mong đợi | Pass |
