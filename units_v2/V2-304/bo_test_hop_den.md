# Kiểm thử Hộp đen hợp nhất — V2-304 (`WriteTeamsMailForm.__init__`)

- **File nguồn:** `src/pretalx/mail/interfaces/forms/compose.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_304_WriteTeamsMailForm___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Reviewer_teams (event_reviewer_teams(self.event)) | Độ dài chuỗi (bước nhảy 1 ký tự) | chuỗi hợp lệ giữa miền | độ dài len(reviewer_teams): 0 (biên rỗng), 1 (cận biên không rỗng) |
| Other_teams (self.event.teams.exclude(is_reviewer=True)) | Độ dài chuỗi (bước nhảy 1 ký tự) | chuỗi hợp lệ giữa miền | độ dài len(other_teams): 0 (biên rỗng), 1 (cận biên không rỗng) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Reviewer_teams (event_reviewer_teams(self.event)) | P1: không rỗng (≥ 1 nhóm reviewer); P2: rỗng (0 nhóm reviewer) | không có |
| Other_teams (self.event.teams.exclude(is_reviewer=True)) | P1: không rỗng (≥ 1 nhóm khác); P2: rỗng (0 nhóm khác) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-304-BB-01` | Phân hoạch | reviewer_teams: P1; other_teams: P1 | reviewer_teams=[R1, R2], other_teams=[O1]; self.fields có "skip_queue" và "recipients" | WriteTeamsMailForm.__init__(form) | "skip_queue" bị xóa khỏi self.fields; recipients.choices gồm 2 optgroup ("Reviewers", [(1, "R1"), (2, "R2")]) và ("Other teams", [(3, "O1")]) | Đúng như kết quả mong đợi | **Pass** |
| `V2-304-BB-02` | Phân hoạch | reviewer_teams: P2; other_teams: P1 | reviewer_teams=[], other_teams=[O1, O2], teams.all()=[O1, O2] | WriteTeamsMailForm.__init__(form) | "skip_queue" bị xóa; recipients.choices là danh sách phẳng [(3, "O1"), (4, "O2")] | Đúng như kết quả mong đợi | **Pass** |
| `V2-304-BB-03` | Phân hoạch | reviewer_teams: P1; other_teams: P2 | reviewer_teams=[R1], other_teams=[], teams.all()=[R1] | WriteTeamsMailForm.__init__(form) | "skip_queue" bị xóa; recipients.choices là danh sách phẳng [(1, "R1")] | Đúng như kết quả mong đợi | **Pass** |
| `V2-304-BB-04` | Phân hoạch | reviewer_teams: P2; other_teams: P2 | reviewer_teams=[], other_teams=[], teams.all()=[] | WriteTeamsMailForm.__init__(form) | "skip_queue" bị xóa; recipients.choices == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-304-BB-05` | Biên | len(reviewer_teams) = 0 (với len(other_teams) = 1) | reviewer_teams=[], other_teams=[O1], teams.all()=[O1] | WriteTeamsMailForm.__init__(form) | recipients.choices == [(10, "O1")] (không tách optgroup) | Đúng như kết quả mong đợi | **Pass** |
| `V2-304-BB-06` | Biên | len(other_teams) = 0 (với len(reviewer_teams) = 1) | reviewer_teams=[R1], other_teams=[], teams.all()=[R1] | WriteTeamsMailForm.__init__(form) | recipients.choices == [(1, "R1")] (không tách optgroup) | Đúng như kết quả mong đợi | **Pass** |
| `V2-304-BB-07` | Cận biên | len(reviewer_teams) = 1, len(other_teams) = 1 (0+1 ở cả hai tập) | reviewer_teams=[R1], other_teams=[O1] | WriteTeamsMailForm.__init__(form) | recipients.choices tách thành 2 optgroup: Reviewers có [(1, "R1")], Other teams có [(10, "O1")] | Đúng như kết quả mong đợi | **Pass** |
