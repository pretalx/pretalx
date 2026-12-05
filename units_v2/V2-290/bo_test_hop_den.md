# Bộ kiểm thử Hộp đen hợp nhất — V2-290 (`remove_team_member`)

- **File nguồn:** `src/pretalx/event/domain/team.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_290_remove_team_member.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `member.api_tokens (tập token hoạt động khớp bộ lọc)` — Kiểu/bước: `date (ε = 1 ngày)`, `nom`: `mốc ngày giữa miền hợp lệ`, Biên & cận biên: số lượng token khớp vòng lặp: 0, 1, 2.
  - ``member.api_tokens` (tập token hoạt động khớp `all_events=True` hoặc `limit_events__in=team.events`)` — Kiểu/bước: `date (YYYY-MM-DD) (ε = 1 ngày)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số lượng token khớp vòng lặp: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `team, member, actor`, ``team`, `member`, `actor``.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `member.api_tokens (tập token hoạt động khớp bộ lọc)` | date (ε = 1 ngày) | mốc ngày giữa miền hợp lệ | P1: rỗng (0 token) → chỉ xóa thành viên và ghi log; P2: không rỗng (>= 1 token) → cập nhật update_token_events cho từng token | không có | số lượng token khớp vòng lặp: 0, 1, 2 |
| `team, member, actor` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: các đối tượng hợp lệ | không có | không có biên số |
| ``member.api_tokens` (tập token hoạt động khớp `all_events=True` hoặc `limit_events__in=team.events`)` | date (YYYY-MM-DD) (ε = 1 ngày) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | số lượng token khớp vòng lặp: 0, 1, 2 |
| ``team`, `member`, `actor`` | int / miền có thứ tự | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-290-BB-01` | Phân hoạch | member.api_tokens: P1; team/member/actor: P1 | member.api_tokens.active().filter(...) trả về [] | remove_team_member(team=team, member=member, actor=actor) | Xóa member khỏi team.members; ghi log 'pretalx.team.remove_member' đúng actor và data; không gọi update_token_events; trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-290-BB-02` | Phân hoạch | member.api_tokens: P2; team/member/actor: P1 | member.api_tokens.active().filter(...) trả về [token1, token2] | remove_team_member(team=team, member=member, actor=actor) | Xóa member, ghi log đúng actor và data; gọi update_token_events cho token1 và token2; trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-290-BB-03` | Biên | số token khớp = 0 | member.api_tokens.active().filter(...) trả về [] | remove_team_member(team=team, member=member, actor=actor) | update_token_events không được gọi (0 lần); trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-290-BB-04` | Cận biên | số token khớp = 1 | member.api_tokens.active().filter(...) trả về [token1] | remove_team_member(team=team, member=member, actor=actor) | update_token_events được gọi đúng 1 lần với token1; trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-290-BB-05` | Cận biên | số token khớp = 2 | member.api_tokens.active().filter(...) trả về [token1, token2] | remove_team_member(team=team, member=member, actor=actor) | update_token_events được gọi 2 lần với token1, token2; trả về None | Đúng như kết quả mong đợi | **Pass** |
