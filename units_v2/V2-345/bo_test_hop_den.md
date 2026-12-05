# Bộ kiểm thử Hộp đen hợp nhất — V2-345 (`TeamMemberDelete.post`)

- **File nguồn:** `src/pretalx/orga/views/organiser.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_345_TeamMemberDelete_post.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `số warnings` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `kết quả remove_team_member/check_access_permissions`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `kết quả remove_team_member/check_access_permissions` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: thành công | P2: ValidationError (mất team có can_change_teams); P3: IntegrityError | Không có biên số – chỉ phân hoạch |
| `số warnings` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: 0; P2: >=1 | - | 0, 1, 2 |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U290-BB-01` | Phân hoạch | kết quả remove_team_member/check_access_permissions: P1; số warnings: P1 | team T có member m và a; còn team khác có can_change_teams; không warning | POST xóa m khỏi T | m không còn trong T; log 'pretalx.team.remove_member'; messages.success 'The member was removed from the team.'; không có warning; redirect action_back_url | Đúng như kết quả mong đợi | **Pass** |
| `U290-BB-02` | Phân hoạch | số warnings: P2 | check_access_permissions trả [('c1','w1'),('c2','w2'),('c3','w3')] | POST xóa m khỏi T | 3 messages.warning 'w1','w2','w3' theo thứ tự; messages.success; redirect | Đúng như kết quả mong đợi | **Pass** |
| `U290-BB-03` | Phân hoạch | kết quả remove_team_member/check_access_permissions: P2 | m là thành viên duy nhất của team duy nhất có can_change_teams | POST xóa m | Giao dịch rollback (m vẫn trong team); messages.error chứa thông điệp 'There must be at least one team with the permission to change teams, ...'; redirect action_back_url. Thực tế: messages.success đã được thêm trước khi exception -> người dùng thấy cả success lẫn error, và str(ValidationError) có dạng "['...']" [NGHI LỖI: success message không rollback; thông điệp lỗi bị bọc dạng list] | XFAIL (NGHI LỖI: success message không rollback; thông điệp lỗi bị bọc dạng list) | **XFAIL** |
| `U290-BB-04` | Phân hoạch | kết quả remove_team_member/check_access_permissions: P3 | remove_team_member ném IntegrityError('dup') | POST xóa m | messages.error 'dup'; redirect action_back_url; không có warning | Đúng như kết quả mong đợi | **Pass** |
| `U290-BB-05` | Biên | warnings: 1 | check_access_permissions trả [('code','w1')] | POST xóa m | 1 messages.warning 'w1'; success; redirect | Đúng như kết quả mong đợi | **Pass** |
| `U290-BB-06` | Cận biên | warnings: 2 | trả [('c1','w1'),('c2','w2')] | POST xóa m | 2 messages.warning 'w1','w2' theo thứ tự | Đúng như kết quả mong đợi | **Pass** |
