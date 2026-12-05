# V2-287 · `create_organiser_with_team` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/domain/organiser.py` (dòng 13–26)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_287_create_organiser_with_team.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``users``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``name`, `slug``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``users`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử vòng lặp `for user in users`: 0 (biên dưới), 1 (cận biên), 2 (cận biên +1) | Xét biên mạnh (OFAT) |
| ``name`, `slug`` | str / độ dài (int) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-287-BB-04 | Biên | `len(users) == 0` (vòng lặp 0 lần, P2) | Stub `transaction.Atomic`, `Organiser`, `Team.objects.create` | `users = []` | `team.members.add` gọi 0 lần; trả về `(organiser, team)` | Đúng như kết quả mong đợi | Pass |
| V2-287-BB-05 | Cận biên | `len(users) == 1` (vòng lặp 1 lần, min+1, P1) | Stub `transaction.Atomic`, `Organiser`, `Team.objects.create` | `users = [u1]` | `team.members.add` gọi 1 lần với `u1`; trả về `(organiser, team)` | Đúng như kết quả mong đợi | Pass |
| V2-287-BB-06 | Cận biên | `len(users) == 2` (vòng lặp 2 lần, min+2, P1) | Stub `transaction.Atomic`, `Organiser`, `Team.objects.create` | `users = [u1, u2]` | `team.members.add` gọi 2 lần lần lượt với `u1`, `u2`; trả về `(organiser, team)` | Đúng như kết quả mong đợi | Pass |
