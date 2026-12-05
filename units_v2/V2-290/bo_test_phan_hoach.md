# V2-290 · `remove_team_member` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/domain/team.py` (dòng 98–114)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_290_remove_team_member.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``member.api_tokens` (tập token hoạt động khớp `all_events=True` hoặc `limit_events__in=team.events`)`, ``team`, `member`, `actor``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``member.api_tokens` (tập token hoạt động khớp `all_events=True` hoặc `limit_events__in=team.events`)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `member.api_tokens` (tập token hoạt động khớp `all_events=True` hoặc `limit_events__in=team.events`) | P1: rỗng (0 token) → chỉ xóa thành viên và ghi log; P2: không rỗng (>= 1 token) → cập nhật `update_token_events` cho từng token | không có | số lượng token khớp vòng lặp: 0, 1, 2 |
| `team`, `member`, `actor` | P1: các đối tượng hợp lệ | không có | không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-290-BB-01 | member.api_tokens: P1; team/member/actor: P1 | `member.api_tokens.active().filter(...)` trả về `[]` | `remove_team_member(team=team, member=member, actor=actor)` | Xóa `member` khỏi `team.members`; ghi log `"pretalx.team.remove_member"` đúng `actor` và `data`; không gọi `update_token_events`; trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-290-BB-02 | member.api_tokens: P2; team/member/actor: P1 | `member.api_tokens.active().filter(...)` trả về `[token1, token2]` | `remove_team_member(team=team, member=member, actor=actor)` | Xóa `member`, ghi log đúng `actor` và `data`; gọi `update_token_events` cho `token1` và `token2`; trả về `None` | Đúng như kết quả mong đợi | Pass |
