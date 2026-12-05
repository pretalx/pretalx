# Kiểm thử Hộp đen hợp nhất — V2-130 (`UserTokenAuthentication.authenticate_credentials`)

- **File nguồn:** `src/pretalx/api/auth.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_130_UserTokenAuthentication_authenticate_credentials.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Token.last_used (so với timestamp - 1 phút) | Ngày giờ (bước nhảy 1 giây) | mốc thời gian giữa khoảng hợp lệ | timestamp - 60 giây (bước ±1 giây: 11:58:59, 11:59:00, 11:59:01 với now = 12:00:00) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Key (tra cứu trong model.objects.active()), Token.user (quyền is_any_organiser).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Key (tra cứu trong model.objects.active()) | P1: khớp token đang hoạt động | P2: không tồn tại / không hoạt động (DoesNotExist → AuthenticationFailed) |
| Token.user (quyền is_any_organiser) | P1: người dùng là organiser (True) | P2: không phải organiser (False → AuthenticationFailed) |
| Token.last_used (so với timestamp - 1 phút) | P1: None (chưa từng dùng → cập nhật & lưu); P2: < timestamp - 1 phút (cũ hơn 1 phút → cập nhật & lưu); P3: >= timestamp - 1 phút (trong vòng 1 phút → không lưu) | Không áp dụng |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-130-BB-01` | Phân hoạch | key: P2 (Invalid) | model.objects.active()...get ném model.DoesNotExist | auth.authenticate_credentials('missing-key') | Ném AuthenticationFailed('Invalid token.') | Đúng như kết quả mong đợi | **Pass** |
| `V2-130-BB-02` | Phân hoạch | key: P1; token.user: P2 (Invalid) | Token active tồn tại, is_any_organiser trả về False | auth.authenticate_credentials('non-orga-key') | Ném AuthenticationFailed('Invalid token.') | Đúng như kết quả mong đợi | **Pass** |
| `V2-130-BB-03` | Phân hoạch | key: P1; token.user: P1; token.last_used: P1 (None) | Token active, organiser, last_used=None, now=2025-01-15 12:00:00 | auth.authenticate_credentials('valid-key') | Trả về (token.user, token); token.last_used == now; gọi token.save(update_fields=['last_used']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-130-BB-04` | Phân hoạch | key: P1; token.user: P1; token.last_used: P2 (< now - 1p) | Token active, organiser, last_used=2025-01-15 11:50:00, now=2025-01-15 12:00:00 | auth.authenticate_credentials('valid-key') | Trả về (token.user, token); token.last_used == now; gọi token.save(update_fields=['last_used']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-130-BB-05` | Phân hoạch | key: P1; token.user: P1; token.last_used: P3 (>= now - 1p) | Token active, organiser, last_used=2025-01-15 11:59:30, now=2025-01-15 12:00:00 | auth.authenticate_credentials('valid-key') | Trả về (token.user, token); giữ nguyên last_used; KHÔNG gọi token.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-130-BB-06` | Cận biên | token.last_used = timestamp - 61s (2025-01-15 11:58:59; ngay dưới biên -1 giây) | now = 2025-01-15 12:00:00, token active, organiser | auth.authenticate_credentials('k') | Cập nhật token.last_used = 2025-01-15 12:00:00, gọi token.save(update_fields=['last_used']), trả về (user, token) | Đúng như kết quả mong đợi | **Pass** |
| `V2-130-BB-07` | Biên | token.last_used = timestamp - 60s (2025-01-15 11:59:00; đúng biên timestamp - 1 phút) | now = 2025-01-15 12:00:00, token active, organiser | auth.authenticate_credentials('k') | Giữ nguyên token.last_used = 2025-01-15 11:59:00, KHÔNG gọi token.save(), trả về (user, token) | Đúng như kết quả mong đợi | **Pass** |
| `V2-130-BB-08` | Cận biên | token.last_used = timestamp - 59s (2025-01-15 11:59:01; ngay trên biên +1 giây) | now = 2025-01-15 12:00:00, token active, organiser | auth.authenticate_credentials('k') | Giữ nguyên token.last_used = 2025-01-15 11:59:01, KHÔNG gọi token.save(), trả về (user, token) | Đúng như kết quả mong đợi | **Pass** |
