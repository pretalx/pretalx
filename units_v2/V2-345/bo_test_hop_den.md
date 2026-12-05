# Kiểm thử Hộp đen hợp nhất — V2-345 (`TeamMemberDelete.post`)

- **File nguồn:** `src/pretalx/orga/views/organiser.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_345_TeamMemberDelete_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số warnings | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | 0, 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Kết quả remove_team_member/check_access_permissions.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Kết quả remove_team_member/check_access_permissions | P1: thành công | P2: ValidationError (mất team có can_change_teams); P3: IntegrityError |
| Số warnings | P1: 0; P2: >=1 | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U290-BB-01` | Phân hoạch | kết quả remove_team_member/check_access_permissions: P1; số warnings: P1 | team T có member m và a; còn team khác có can_change_teams; không warning | POST xóa m khỏi T | m không còn trong T; log 'pretalx.team.remove_member'; messages.success 'The member was removed from the team.'; không có warning; redirect action_back_url | Đúng như kết quả mong đợi | **Pass** |
| `U290-BB-02` | Phân hoạch | số warnings: P2 | check_access_permissions trả [('c1','w1'),('c2','w2'),('c3','w3')] | POST xóa m khỏi T | 3 messages.warning 'w1','w2','w3' theo thứ tự; messages.success; redirect | Đúng như kết quả mong đợi | **Pass** |
| `U290-BB-03` | Phân hoạch | kết quả remove_team_member/check_access_permissions: P2 | m là thành viên duy nhất của team duy nhất có can_change_teams | POST xóa m | Giao dịch rollback (m vẫn trong team); messages.error chứa thông điệp 'There must be at least one team with the permission to change teams, ...'; redirect action_back_url. Thực tế: messages.success đã được thêm trước khi exception -> người dùng thấy cả success lẫn error, và str(ValidationError) có dạng "['...']" [NGHI LỖI: success message không rollback; thông điệp lỗi bị bọc dạng list] | XFAIL (NGHI LỖI: success message không rollback; thông điệp lỗi bị bọc dạng list) | **XFAIL** |
| `U290-BB-04` | Phân hoạch | kết quả remove_team_member/check_access_permissions: P3 | remove_team_member ném IntegrityError('dup') | POST xóa m | messages.error 'dup'; redirect action_back_url; không có warning | Đúng như kết quả mong đợi | **Pass** |
| `U290-BB-05` | Biên | warnings: 1 | check_access_permissions trả [('code','w1')] | POST xóa m | 1 messages.warning 'w1'; success; redirect | Đúng như kết quả mong đợi | **Pass** |
| `U290-BB-06` | Cận biên | warnings: 2 | trả [('c1','w1'),('c2','w2')] | POST xóa m | 2 messages.warning 'w1','w2' theo thứ tự | Đúng như kết quả mong đợi | **Pass** |
