# Bộ kiểm thử Hộp đen hợp nhất — V2-304 (`WriteTeamsMailForm.__init__`)

- **File nguồn:** `src/pretalx/mail/interfaces/forms/compose.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_304_WriteTeamsMailForm___init.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `reviewer_teams (event_reviewer_teams(self.event))` — Kiểu/bước: `str / độ dài (ε = 1 ký tự)`, `nom`: `chuỗi hợp lệ giữa miền`, Biên & cận biên: độ dài len(reviewer_teams): 0 (biên rỗng), 1 (cận biên không rỗng).
  - `other_teams (self.event.teams.exclude(is_reviewer=True))` — Kiểu/bước: `str / độ dài (ε = 1 ký tự)`, `nom`: `chuỗi hợp lệ giữa miền`, Biên & cận biên: độ dài len(other_teams): 0 (biên rỗng), 1 (cận biên không rỗng).
  - ``reviewer_teams` (`event_reviewer_teams(self.event)`)` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài `len(reviewer_teams)`: 0 (biên rỗng), 1 (cận biên không rỗng).
  - ``other_teams` (`self.event.teams.exclude(is_reviewer=True)`)` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài `len(other_teams)`: 0 (biên rỗng), 1 (cận biên không rỗng).

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `reviewer_teams (event_reviewer_teams(self.event))` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: không rỗng (≥ 1 nhóm reviewer); P2: rỗng (0 nhóm reviewer) | không có | độ dài len(reviewer_teams): 0 (biên rỗng), 1 (cận biên không rỗng) |
| `other_teams (self.event.teams.exclude(is_reviewer=True))` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: không rỗng (≥ 1 nhóm khác); P2: rỗng (0 nhóm khác) | không có | độ dài len(other_teams): 0 (biên rỗng), 1 (cận biên không rỗng) |
| ``reviewer_teams` (`event_reviewer_teams(self.event)`)` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | độ dài `len(reviewer_teams)`: 0 (biên rỗng), 1 (cận biên không rỗng) |
| ``other_teams` (`self.event.teams.exclude(is_reviewer=True)`)` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | độ dài `len(other_teams)`: 0 (biên rỗng), 1 (cận biên không rỗng) |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-304-BB-01` | Phân hoạch | reviewer_teams: P1; other_teams: P1 | reviewer_teams=[R1, R2], other_teams=[O1]; self.fields có "skip_queue" và "recipients" | WriteTeamsMailForm.__init__(form) | "skip_queue" bị xóa khỏi self.fields; recipients.choices gồm 2 optgroup ("Reviewers", [(1, "R1"), (2, "R2")]) và ("Other teams", [(3, "O1")]) | Đúng như kết quả mong đợi | **Pass** |
| `V2-304-BB-02` | Phân hoạch | reviewer_teams: P2; other_teams: P1 | reviewer_teams=[], other_teams=[O1, O2], teams.all()=[O1, O2] | WriteTeamsMailForm.__init__(form) | "skip_queue" bị xóa; recipients.choices là danh sách phẳng [(3, "O1"), (4, "O2")] | Đúng như kết quả mong đợi | **Pass** |
| `V2-304-BB-03` | Phân hoạch | reviewer_teams: P1; other_teams: P2 | reviewer_teams=[R1], other_teams=[], teams.all()=[R1] | WriteTeamsMailForm.__init__(form) | "skip_queue" bị xóa; recipients.choices là danh sách phẳng [(1, "R1")] | Đúng như kết quả mong đợi | **Pass** |
| `V2-304-BB-04` | Phân hoạch | reviewer_teams: P2; other_teams: P2 | reviewer_teams=[], other_teams=[], teams.all()=[] | WriteTeamsMailForm.__init__(form) | "skip_queue" bị xóa; recipients.choices == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-304-BB-05` | Biên | len(reviewer_teams) = 0 (với len(other_teams) = 1) | reviewer_teams=[], other_teams=[O1], teams.all()=[O1] | WriteTeamsMailForm.__init__(form) | recipients.choices == [(10, "O1")] (không tách optgroup) | Đúng như kết quả mong đợi | **Pass** |
| `V2-304-BB-06` | Biên | len(other_teams) = 0 (với len(reviewer_teams) = 1) | reviewer_teams=[R1], other_teams=[], teams.all()=[R1] | WriteTeamsMailForm.__init__(form) | recipients.choices == [(1, "R1")] (không tách optgroup) | Đúng như kết quả mong đợi | **Pass** |
| `V2-304-BB-07` | Cận biên | len(reviewer_teams) = 1, len(other_teams) = 1 (0+1 ở cả hai tập) | reviewer_teams=[R1], other_teams=[O1] | WriteTeamsMailForm.__init__(form) | recipients.choices tách thành 2 optgroup: Reviewers có [(1, "R1")], Other teams có [(10, "O1")] | Đúng như kết quả mong đợi | **Pass** |
