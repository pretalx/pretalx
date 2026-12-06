# Kiểm thử Hộp đen hợp nhất — V2-345 (`TeamMemberDelete.post`)

- **File nguồn:** `src/pretalx/orga/views/organiser.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_345_TeamMemberDelete_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số cảnh báo quyền sau khi gỡ thành viên (check_access_permissions) | Số lượng phần tử (bước nhảy 1) | 3 cảnh báo | 0 cảnh báo (rỗng, không thể < 0); 1 cảnh báo; 2 cảnh báo |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Kết quả gỡ thành viên (remove_team_member).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Kết quả gỡ thành viên (remove_team_member) | P1: gỡ thành viên thành công | P2: vi phạm ràng buộc nhóm quản trị (ValidationError); P3: lỗi toàn vẹn dữ liệu (IntegrityError) |
| Danh sách cảnh báo quyền (check_access_permissions) | P1: rỗng (0 cảnh báo); P2: có ít nhất 1 cảnh báo (>= 1 cảnh báo) | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-345-BB-01` | Phân hoạch | kết quả remove_team_member/check_access_permissions: P1; số warnings: P1 | team T có member m và a; còn team khác có can_change_teams; không warning | POST xóa m khỏi T | m không còn trong T; log 'pretalx.team.remove_member'; messages.success 'The member was removed from the team.'; không có warning; redirect action_back_url | Đúng như kết quả mong đợi | **Pass** |
| `V2-345-BB-02` | Phân hoạch | số warnings: P2 | check_access_permissions trả [('c1','w1'),('c2','w2'),('c3','w3')] | POST xóa m khỏi T | 3 messages.warning 'w1','w2','w3' theo thứ tự; messages.success; redirect | Đúng như kết quả mong đợi | **Pass** |
| `V2-345-BB-03` | Phân hoạch | kết quả remove_team_member/check_access_permissions: P2 | m là thành viên duy nhất của team duy nhất có can_change_teams | POST xóa m | Giao dịch rollback (m vẫn trong team); messages.error chứa thông điệp 'There must be at least one team with the permission to change teams, ...'; redirect action_back_url. Thực tế: messages.success đã được thêm trước khi exception -> người dùng thấy cả success lẫn error, và str(ValidationError) có dạng "['...']" [NGHI LỖI: success message không rollback; thông điệp lỗi bị bọc dạng list] | Fail (NGHI LỖI: success message không rollback; thông điệp lỗi bị bọc dạng list) | **Fail** |
| `V2-345-BB-04` | Phân hoạch | kết quả remove_team_member/check_access_permissions: P3 | remove_team_member ném IntegrityError('dup') | POST xóa m | messages.error 'dup'; redirect action_back_url; không có warning | Đúng như kết quả mong đợi | **Pass** |
| `V2-345-BB-05` | Biên | warnings: 1 | check_access_permissions trả [('code','w1')] | POST xóa m | 1 messages.warning 'w1'; success; redirect | Đúng như kết quả mong đợi | **Pass** |
| `V2-345-BB-06` | Cận biên | warnings: 2 | trả [('c1','w1'),('c2','w2')] | POST xóa m | 2 messages.warning 'w1','w2' theo thứ tự | Đúng như kết quả mong đợi | **Pass** |
| `V2-345-BB-07` | Biên | warnings: 0 (rỗng, không thể < 0) | check_access_permissions trả [] | POST xóa m | 0 messages.warning; messages.success; redirect action_back_url | Đúng như kết quả mong đợi | **Pass** |
