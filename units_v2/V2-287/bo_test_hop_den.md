# Bộ kiểm thử Hộp đen hợp nhất — V2-287 (`create_organiser_with_team`)

- **File nguồn:** `src/pretalx/event/domain/organiser.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_287_create_organiser_with_team.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `users` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử vòng lặp `for user in users`: 0 (biên dưới), 1 (cận biên), 2 (cận biên +1).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `name, slug`, ``name`, `slug``.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `name, slug` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: chuỗi hợp lệ (vượt qua organiser.full_clean()) → tạo organiser & team | P2: dữ liệu không hợp lệ (khiến organiser.full_clean() ném ValidationError) | không có biên số |
| `users` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: danh sách có >= 1 user → thêm từng user vào team.members; P2: danh sách rỗng [] → tạo team không có thành viên; P3: None (tham số mặc định) → mong đợi tạo team không có thành viên | không có | số phần tử vòng lặp `for user in users`: 0 (biên dưới), 1 (cận biên), 2 (cận biên +1) |
| ``name`, `slug`` | str / độ dài (int) | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-287-BB-01` | Phân hoạch | name/slug: P1; users: P1 | Stub transaction.Atomic, Organiser, Team.objects.create | create_organiser_with_team(name='PyCon', slug='pycon', users=[u1, u2]) | Gọi full_clean(), save(), tạo team 'Team PyCon' với 3 quyền True, thêm u1, u2, trả về (organiser, team) | Đúng như kết quả mong đợi | **Pass** |
| `V2-287-BB-02` | Phân hoạch | name/slug: P1; users: P2 | Stub transaction.Atomic, Organiser, Team.objects.create | create_organiser_with_team(name='PyCon', slug='pycon', users=[]) | Tạo organiser & team, team.members.add không được gọi, trả về (organiser, team) | Đúng như kết quả mong đợi | **Pass** |
| `V2-287-BB-03` | Phân hoạch | name/slug: P1; users: P3 (None mặc định) | Stub transaction.Atomic, Organiser, Team.objects.create | create_organiser_with_team(name='PyCon', slug='pycon') | Mong đợi tạo organiser & team với 0 thành viên; thực tế ném TypeError: 'NoneType' object is not iterable [NGHI LỖI: tham số mặc định users=None không được kiểm tra trước vòng lặp for user in users] | XFAIL (NGHI LỖI: tham số mặc định users=None gây TypeError tại vòng lặp for user in users) | **XFAIL** |
| `V2-287-BB-04` | Biên | len(users) == 0 (vòng lặp 0 lần, P2) | Stub transaction.Atomic, Organiser, Team.objects.create | users = [] | team.members.add gọi 0 lần; trả về (organiser, team) | Đúng như kết quả mong đợi | **Pass** |
| `V2-287-BB-05` | Cận biên | len(users) == 1 (vòng lặp 1 lần, min+1, P1) | Stub transaction.Atomic, Organiser, Team.objects.create | users = [u1] | team.members.add gọi 1 lần với u1; trả về (organiser, team) | Đúng như kết quả mong đợi | **Pass** |
| `V2-287-BB-06` | Cận biên | len(users) == 2 (vòng lặp 2 lần, min+2, P1) | Stub transaction.Atomic, Organiser, Team.objects.create | users = [u1, u2] | team.members.add gọi 2 lần lần lượt với u1, u2; trả về (organiser, team) | Đúng như kết quả mong đợi | **Pass** |
