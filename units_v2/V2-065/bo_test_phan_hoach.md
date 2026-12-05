# V2-065 · `update_token_events` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/domain/auth_token.py` (dòng 10–33)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_065_update_token_events.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `token.user.get_events_with_any_permission()`, `token.limit_events so với permitted`, `token.user.is_administrator`, `token.all_events`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`token.user.get_events_with_any_permission()`, `token.limit_events so với permitted`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| token.user.is_administrator | P1: True → return sớm; P2: False | - | không có biên số – chỉ phân hoạch |
| token.all_events | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| token.user.get_events_with_any_permission() | P1: rỗng; P2: không rỗng | - | số sự kiện còn quyền: 0 và 1 |
| token.limit_events so với permitted | P1: limit_events ⊆ permitted (to_remove rỗng); P2: giao một phần (còn lại ≥ 1 sau khi gỡ); P3: không giao (còn lại 0 sau khi gỡ) | - | số sự kiện còn lại trong limit_events sau khi gỡ: 0 và 1 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-065-BB-01 | is_administrator: P1 (True) | all_events=True, permitted=[] | token (admin) | Trả về None, không đặt expires, không gọi save() | Đúng như kết quả mong đợi | Pass |
| V2-065-BB-02 | is_administrator: P2; all_events: P1; permitted: P1 (rỗng) | expires=None | token (all_events=True, permitted=[]) | token.expires == now(), gọi token.save(update_fields=['expires']) | Đúng như kết quả mong đợi | Pass |
| V2-065-BB-03 | is_administrator: P2; all_events: P1; permitted: P2 (có sự kiện) | expires=None | token (all_events=True, permitted=[e1]) | token.expires vẫn None, không gọi save() | Đúng như kết quả mong đợi | Pass |
| V2-065-BB-04 | is_administrator: P2; all_events: P2; limit_events: P1 (to_remove rỗng) | limit_events=[e1], permitted=[e1, e2] | token | Không gọi remove(), không gọi save() | Đúng như kết quả mong đợi | Pass |
| V2-065-BB-05 | is_administrator: P2; all_events: P2; limit_events: P2 (còn lại 1 sự kiện) | limit_events=[e1, e2], permitted=[e1] | token | Gỡ e2 khỏi limit_events, không đặt expires, không gọi save() | Đúng như kết quả mong đợi | Pass |
| V2-065-BB-06 | is_administrator: P2; all_events: P2; limit_events: P3 (còn lại 0 sự kiện) | limit_events=[e2], permitted=[e1] | token | Gỡ e2, đặt token.expires == now(), gọi token.save(update_fields=['expires']) | Đúng như kết quả mong đợi | Pass |
