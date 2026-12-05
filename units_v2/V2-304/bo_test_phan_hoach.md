# V2-304 · `WriteTeamsMailForm.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/interfaces/forms/compose.py` (dòng 44–61)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_304_WriteTeamsMailForm___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``reviewer_teams` (`event_reviewer_teams(self.event)`)`, ``other_teams` (`self.event.teams.exclude(is_reviewer=True)`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``reviewer_teams` (`event_reviewer_teams(self.event)`)`, ``other_teams` (`self.event.teams.exclude(is_reviewer=True)`)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `reviewer_teams` (`event_reviewer_teams(self.event)`) | P1: không rỗng (≥ 1 nhóm reviewer); P2: rỗng (0 nhóm reviewer) | không có | độ dài `len(reviewer_teams)`: 0 (biên rỗng), 1 (cận biên không rỗng) |
| `other_teams` (`self.event.teams.exclude(is_reviewer=True)`) | P1: không rỗng (≥ 1 nhóm khác); P2: rỗng (0 nhóm khác) | không có | độ dài `len(other_teams)`: 0 (biên rỗng), 1 (cận biên không rỗng) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-304-BB-01 | `reviewer_teams`: P1; `other_teams`: P1 | `reviewer_teams=[R1, R2]`, `other_teams=[O1]`; `self.fields` có `"skip_queue"` và `"recipients"` | `WriteTeamsMailForm.__init__(form)` | `"skip_queue"` bị xóa khỏi `self.fields`; `recipients.choices` gồm 2 optgroup `("Reviewers", [(1, "R1"), (2, "R2")])` và `("Other teams", [(3, "O1")])` | Đúng như kết quả mong đợi | Pass |
| V2-304-BB-02 | `reviewer_teams`: P2; `other_teams`: P1 | `reviewer_teams=[]`, `other_teams=[O1, O2]`, `teams.all()=[O1, O2]` | `WriteTeamsMailForm.__init__(form)` | `"skip_queue"` bị xóa; `recipients.choices` là danh sách phẳng `[(3, "O1"), (4, "O2")]` | Đúng như kết quả mong đợi | Pass |
| V2-304-BB-03 | `reviewer_teams`: P1; `other_teams`: P2 | `reviewer_teams=[R1]`, `other_teams=[]`, `teams.all()=[R1]` | `WriteTeamsMailForm.__init__(form)` | `"skip_queue"` bị xóa; `recipients.choices` là danh sách phẳng `[(1, "R1")]` | Đúng như kết quả mong đợi | Pass |
| V2-304-BB-04 | `reviewer_teams`: P2; `other_teams`: P2 | `reviewer_teams=[]`, `other_teams=[]`, `teams.all()=[]` | `WriteTeamsMailForm.__init__(form)` | `"skip_queue"` bị xóa; `recipients.choices == []` | Đúng như kết quả mong đợi | Pass |
