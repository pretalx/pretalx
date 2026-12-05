# Kiểm thử Hộp đen hợp nhất — V2-065 (`update_token_events`)

- **File nguồn:** `src/pretalx/person/domain/auth_token.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_065_update_token_events.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Token.user.get_events_with_any_permission() | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | số sự kiện còn quyền: 0 và 1 |
| Token.limit_events so với permitted | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | số sự kiện còn lại trong limit_events sau khi gỡ: 0 và 1 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Token.user.is_administrator, Token.all_events.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Token.user.is_administrator | P1: True → return sớm; P2: False | — |
| Token.all_events | P1: True; P2: False | — |
| Token.user.get_events_with_any_permission() | P1: rỗng; P2: không rỗng | — |
| Token.limit_events so với permitted | P1: limit_events ⊆ permitted (to_remove rỗng); P2: giao một phần (còn lại ≥ 1 sau khi gỡ); P3: không giao (còn lại 0 sau khi gỡ) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-065-BB-01` | Phân hoạch | is_administrator: P1 (True) | all_events=True, permitted=[] | token (admin) | Trả về None, không đặt expires, không gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-02` | Phân hoạch | is_administrator: P2; all_events: P1; permitted: P1 (rỗng) | expires=None | token (all_events=True, permitted=[]) | token.expires == now(), gọi token.save(update_fields=['expires']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-03` | Phân hoạch | is_administrator: P2; all_events: P1; permitted: P2 (có sự kiện) | expires=None | token (all_events=True, permitted=[e1]) | token.expires vẫn None, không gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-04` | Phân hoạch | is_administrator: P2; all_events: P2; limit_events: P1 (to_remove rỗng) | limit_events=[e1], permitted=[e1, e2] | token | Không gọi remove(), không gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-05` | Phân hoạch | is_administrator: P2; all_events: P2; limit_events: P2 (còn lại 1 sự kiện) | limit_events=[e1, e2], permitted=[e1] | token | Gỡ e2 khỏi limit_events, không đặt expires, không gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-06` | Phân hoạch | is_administrator: P2; all_events: P2; limit_events: P3 (còn lại 0 sự kiện) | limit_events=[e2], permitted=[e1] | token | Gỡ e2, đặt token.expires == now(), gọi token.save(update_fields=['expires']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-07` | Biên | all_events=True, len(permitted) == 0 | expires=None | token (all_events=True, permitted=[]) | Token hết hạn (expires=now), gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-08` | Cận biên | all_events=True, len(permitted) == 1 | expires=None | token (all_events=True, permitted=['e1']) | Không hết hạn, không gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-09` | Biên | all_events=False, số sự kiện còn lại sau khi gỡ == 0 | limit_events=['e1'], permitted=[] | token | Gỡ 'e1', token hết hạn, gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-10` | Cận biên | all_events=False, số sự kiện còn lại sau khi gỡ == 1 | limit_events=['e1', 'e2'], permitted=['e1'] | token | Gỡ 'e2', còn 'e1', không hết hạn, không gọi save() | Đúng như kết quả mong đợi | **Pass** |
