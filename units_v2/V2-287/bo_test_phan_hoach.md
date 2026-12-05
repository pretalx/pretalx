# V2-287 · `create_organiser_with_team` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/domain/organiser.py` (dòng 13–26)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_287_create_organiser_with_team.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``users``, ``name`, `slug``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``users``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `name`, `slug` | P1: chuỗi hợp lệ (vượt qua `organiser.full_clean()`) → tạo organiser & team | P2: dữ liệu không hợp lệ (khiến `organiser.full_clean()` ném `ValidationError`) | không có biên số |
| `users` | P1: danh sách có >= 1 user → thêm từng user vào `team.members`; P2: danh sách rỗng `[]` → tạo team không có thành viên; P3: `None` (tham số mặc định) → mong đợi tạo team không có thành viên | không có | số phần tử vòng lặp `for user in users`: 0 (biên dưới), 1 (cận biên), 2 (cận biên +1) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-287-BB-01 | `name`/`slug`: P1; `users`: P1 | Stub `transaction.Atomic`, `Organiser`, `Team.objects.create` | `create_organiser_with_team(name="PyCon", slug="pycon", users=[u1, u2])` | Gọi `full_clean()`, `save()`, tạo team `"Team PyCon"` với 3 quyền `True`, thêm `u1`, `u2`, trả về `(organiser, team)` | Đúng như kết quả mong đợi | Pass |
| V2-287-BB-02 | `name`/`slug`: P1; `users`: P2 | Stub `transaction.Atomic`, `Organiser`, `Team.objects.create` | `create_organiser_with_team(name="PyCon", slug="pycon", users=[])` | Tạo organiser & team, `team.members.add` không được gọi, trả về `(organiser, team)` | Đúng như kết quả mong đợi | Pass |
| V2-287-BB-03 | `name`/`slug`: P1; `users`: P3 (`None` mặc định) | Stub `transaction.Atomic`, `Organiser`, `Team.objects.create` | `create_organiser_with_team(name="PyCon", slug="pycon")` | Mong đợi tạo organiser & team với 0 thành viên; thực tế ném `TypeError: 'NoneType' object is not iterable` [NGHI LỖI: tham số mặc định `users=None` không được kiểm tra trước vòng lặp `for user in users`] | XFAIL (NGHI LỖI: tham số mặc định users=None gây TypeError tại vòng lặp for user in users) | XFAIL |
