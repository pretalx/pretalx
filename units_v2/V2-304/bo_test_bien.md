# V2-304 · `WriteTeamsMailForm.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/interfaces/forms/compose.py` (dòng 44–61)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_304_WriteTeamsMailForm___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``reviewer_teams` (`event_reviewer_teams(self.event)`)`, ``other_teams` (`self.event.teams.exclude(is_reviewer=True)`)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``reviewer_teams` (`event_reviewer_teams(self.event)`)` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài `len(reviewer_teams)`: 0 (biên rỗng), 1 (cận biên không rỗng) | Xét biên mạnh (OFAT) |
| ``other_teams` (`self.event.teams.exclude(is_reviewer=True)`)` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài `len(other_teams)`: 0 (biên rỗng), 1 (cận biên không rỗng) | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-304-BB-05 | Biên | `len(reviewer_teams) = 0` (với `len(other_teams) = 1`) | `reviewer_teams=[]`, `other_teams=[O1]`, `teams.all()=[O1]` | `WriteTeamsMailForm.__init__(form)` | `recipients.choices == [(10, "O1")]` (không tách optgroup) | Đúng như kết quả mong đợi | Pass |
| V2-304-BB-06 | Biên | `len(other_teams) = 0` (với `len(reviewer_teams) = 1`) | `reviewer_teams=[R1]`, `other_teams=[]`, `teams.all()=[R1]` | `WriteTeamsMailForm.__init__(form)` | `recipients.choices == [(1, "R1")]` (không tách optgroup) | Đúng như kết quả mong đợi | Pass |
| V2-304-BB-07 | Cận biên | `len(reviewer_teams) = 1`, `len(other_teams) = 1` (0+1 ở cả hai tập) | `reviewer_teams=[R1]`, `other_teams=[O1]` | `WriteTeamsMailForm.__init__(form)` | `recipients.choices` tách thành 2 optgroup: `Reviewers` có `[(1, "R1")]`, `Other teams` có `[(10, "O1")]` | Đúng như kết quả mong đợi | Pass |
