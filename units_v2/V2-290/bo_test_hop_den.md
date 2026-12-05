# Kiểm thử Hộp đen hợp nhất — V2-290 (`remove_team_member`)

- **File nguồn:** `src/pretalx/event/domain/team.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_290_remove_team_member.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Member.api_tokens (tập token hoạt động khớp bộ lọc) | Ngày (bước nhảy 1 ngày) | mốc ngày giữa miền hợp lệ | số lượng token khớp vòng lặp: 0, 1, 2 |
| Member.api_tokens (tập token hoạt động khớp all_events=True hoặc limit_events__in=team.events) | date (YYYY-MM-DD) (ε = 1 ngày) | mức bình thường giữa vùng hợp lệ | số lượng token khớp vòng lặp: 0, 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Team, member, actor.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Member.api_tokens (tập token hoạt động khớp bộ lọc) | P1: rỗng (0 token) → chỉ xóa thành viên và ghi log; P2: không rỗng (>= 1 token) → cập nhật update_token_events cho từng token | không có |
| Team, member, actor | P1: các đối tượng hợp lệ | không có |
| Member.api_tokens (tập token hoạt động khớp all_events=True hoặc limit_events__in=team.events) | Theo điều kiện đầu vào hợp lệ | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-290-BB-01` | Phân hoạch | member.api_tokens: P1; team/member/actor: P1 | member.api_tokens.active().filter(...) trả về [] | remove_team_member(team=team, member=member, actor=actor) | Xóa member khỏi team.members; ghi log 'pretalx.team.remove_member' đúng actor và data; không gọi update_token_events; trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-290-BB-02` | Phân hoạch | member.api_tokens: P2; team/member/actor: P1 | member.api_tokens.active().filter(...) trả về [token1, token2] | remove_team_member(team=team, member=member, actor=actor) | Xóa member, ghi log đúng actor và data; gọi update_token_events cho token1 và token2; trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-290-BB-03` | Biên | số token khớp = 0 | member.api_tokens.active().filter(...) trả về [] | remove_team_member(team=team, member=member, actor=actor) | update_token_events không được gọi (0 lần); trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-290-BB-04` | Cận biên | số token khớp = 1 | member.api_tokens.active().filter(...) trả về [token1] | remove_team_member(team=team, member=member, actor=actor) | update_token_events được gọi đúng 1 lần với token1; trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-290-BB-05` | Cận biên | số token khớp = 2 | member.api_tokens.active().filter(...) trả về [token1, token2] | remove_team_member(team=team, member=member, actor=actor) | update_token_events được gọi 2 lần với token1, token2; trả về None | Đúng như kết quả mong đợi | **Pass** |
