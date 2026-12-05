# V2-290 · `remove_team_member` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/domain/team.py` (dòng 98–114)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_290_remove_team_member.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``member.api_tokens` (tập token hoạt động khớp `all_events=True` hoặc `limit_events__in=team.events`)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``team`, `member`, `actor``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``member.api_tokens` (tập token hoạt động khớp `all_events=True` hoặc `limit_events__in=team.events`)` | date (YYYY-MM-DD) (`ε = 1 ngày`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số lượng token khớp vòng lặp: 0, 1, 2 | Xét biên mạnh (OFAT) |
| ``team`, `member`, `actor`` | int / miền có thứ tự | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-290-BB-03 | Biên | số token khớp = 0 | `member.api_tokens.active().filter(...)` trả về `[]` | `remove_team_member(team=team, member=member, actor=actor)` | `update_token_events` không được gọi (0 lần); trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-290-BB-04 | Cận biên | số token khớp = 1 | `member.api_tokens.active().filter(...)` trả về `[token1]` | `remove_team_member(team=team, member=member, actor=actor)` | `update_token_events` được gọi đúng 1 lần với `token1`; trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-290-BB-05 | Cận biên | số token khớp = 2 | `member.api_tokens.active().filter(...)` trả về `[token1, token2]` | `remove_team_member(team=team, member=member, actor=actor)` | `update_token_events` được gọi 2 lần với `token1`, `token2`; trả về `None` | Đúng như kết quả mong đợi | Pass |
