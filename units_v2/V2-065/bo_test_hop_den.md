# Kiểm thử Hộp đen hợp nhất — V2-065 (`update_token_events`)

- **File nguồn:** `src/pretalx/person/domain/auth_token.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_065_update_token_events.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số sự kiện người dùng còn quyền | Số lượng phần tử (bước nhảy 1) | 3 sự kiện | 0 (không thể < 0), 1 |
| Số sự kiện hợp lệ trong token.limit_events | Số lượng phần tử (bước nhảy 1) | 3 sự kiện | 0 (không thể < 0), 1 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Quyền quản trị viên (`is_administrator`), Phạm vi toàn bộ sự kiện (`all_events`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Quyền quản trị viên (is_administrator) | P1: True → thoát sớm; P2: False | — |
| Phạm vi toàn bộ sự kiện (all_events) | P1: True; P2: False | — |
| Số sự kiện người dùng còn quyền | P1: 0 sự kiện (rỗng); P2: từ 1 sự kiện trở lên | — |
| Danh sách sự kiện giới hạn (token.limit_events) | P1: toàn bộ còn quyền (không cần gỡ); P2: còn ít nhất 1 sự kiện sau khi gỡ; P3: không còn sự kiện nào sau khi gỡ (0 sự kiện) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-065-BB-01` | Phân hoạch | is_administrator: P1 (True) | all_events=True, permitted=[] | token (admin) | Trả về None, không đặt expires, không gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-02` | Phân hoạch | is_administrator: P2; all_events: P1; Số sự kiện còn quyền: P1 (rỗng) | expires=None | token (all_events=True, permitted=[]) | token.expires == now(), gọi token.save(update_fields=['expires']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-03` | Phân hoạch | is_administrator: P2; all_events: P1; Số sự kiện còn quyền: P2 (có sự kiện) | expires=None | token (all_events=True, permitted=[e1]) | token.expires vẫn None, không gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-04` | Phân hoạch | is_administrator: P2; all_events: P2; token.limit_events: P1 (không cần gỡ) | limit_events=[e1], permitted=[e1, e2] | token | Không gọi remove(), không gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-05` | Phân hoạch | is_administrator: P2; all_events: P2; token.limit_events: P2 (còn lại 1 sự kiện) | limit_events=[e1, e2], permitted=[e1] | token | Gỡ e2 khỏi limit_events, không đặt expires, không gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-06` | Phân hoạch | is_administrator: P2; all_events: P2; token.limit_events: P3 (còn lại 0 sự kiện) | limit_events=[e2], permitted=[e1] | token | Gỡ e2, đặt token.expires == now(), gọi token.save(update_fields=['expires']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-07` | Biên | Số sự kiện người dùng còn quyền = 0 | all_events=True, expires=None | token (all_events=True, permitted=[]) | Token hết hạn (expires=now), gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-08` | Cận biên | Số sự kiện người dùng còn quyền = 1 | all_events=True, expires=None | token (all_events=True, permitted=['e1']) | Không hết hạn, không gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-09` | Biên | Số sự kiện hợp lệ trong token.limit_events = 0 | all_events=False, limit_events=['e1'], permitted=[] | token | Gỡ 'e1', token hết hạn, gọi save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-065-BB-10` | Cận biên | Số sự kiện hợp lệ trong token.limit_events = 1 | all_events=False, limit_events=['e1', 'e2'], permitted=['e1'] | token | Gỡ 'e2', còn 'e1', không hết hạn, không gọi save() | Đúng như kết quả mong đợi | **Pass** |
