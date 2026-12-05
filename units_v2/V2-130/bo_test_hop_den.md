# Bộ kiểm thử Hộp đen hợp nhất — V2-130 (`UserTokenAuthentication.authenticate_credentials`)

- **File nguồn:** `src/pretalx/api/auth.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_130_UserTokenAuthentication_authenticate_credentials.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `token.last_used (so với timestamp - 1 phút)` — Kiểu/bước: `datetime (ε = 1 giây)`, `nom`: `mốc thời gian giữa khoảng hợp lệ`, Biên & cận biên: timestamp - 60 giây (bước ±1 giây: 11:58:59, 11:59:00, 11:59:01 với now = 12:00:00).
  - ``token.last_used` (so với `timestamp - 1 phút`)` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `timestamp - 60 giây` (bước ±1 giây: `11:58:59`, `11:59:00`, `11:59:01` với `now = 12:00:00`).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `key (tra cứu trong model.objects.active())`, `token.user (quyền is_any_organiser)`, ``key` (tra cứu trong `model.objects.active()`)`, ``token.user` (quyền `is_any_organiser`)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `key (tra cứu trong model.objects.active())` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: khớp token đang hoạt động | P2: không tồn tại / không hoạt động (DoesNotExist → AuthenticationFailed) | không có biên số |
| `token.user (quyền is_any_organiser)` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: người dùng là organiser (True) | P2: không phải organiser (False → AuthenticationFailed) | không có biên số |
| `token.last_used (so với timestamp - 1 phút)` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: None (chưa từng dùng → cập nhật & lưu); P2: < timestamp - 1 phút (cũ hơn 1 phút → cập nhật & lưu); P3: >= timestamp - 1 phút (trong vòng 1 phút → không lưu) | Không áp dụng | timestamp - 60 giây (bước ±1 giây: 11:58:59, 11:59:00, 11:59:01 với now = 12:00:00) |
| ``token.last_used` (so với `timestamp - 1 phút`)` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | `timestamp - 60 giây` (bước ±1 giây: `11:58:59`, `11:59:00`, `11:59:01` với `now = 12:00:00`) |
| ``key` (tra cứu trong `model.objects.active()`)` | int / miền có thứ tự | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |
| ``token.user` (quyền `is_any_organiser`)` | bool | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-130-BB-01` | Phân hoạch | key: P2 (Invalid) | model.objects.active()...get ném model.DoesNotExist | auth.authenticate_credentials('missing-key') | Ném AuthenticationFailed('Invalid token.') | Đúng như kết quả mong đợi | **Pass** |
| `V2-130-BB-02` | Phân hoạch | key: P1; token.user: P2 (Invalid) | Token active tồn tại, is_any_organiser trả về False | auth.authenticate_credentials('non-orga-key') | Ném AuthenticationFailed('Invalid token.') | Đúng như kết quả mong đợi | **Pass** |
| `V2-130-BB-03` | Phân hoạch | key: P1; token.user: P1; token.last_used: P1 (None) | Token active, organiser, last_used=None, now=2025-01-15 12:00:00 | auth.authenticate_credentials('valid-key') | Trả về (token.user, token); token.last_used == now; gọi token.save(update_fields=['last_used']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-130-BB-04` | Phân hoạch | key: P1; token.user: P1; token.last_used: P2 (< now - 1p) | Token active, organiser, last_used=2025-01-15 11:50:00, now=2025-01-15 12:00:00 | auth.authenticate_credentials('valid-key') | Trả về (token.user, token); token.last_used == now; gọi token.save(update_fields=['last_used']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-130-BB-05` | Phân hoạch | key: P1; token.user: P1; token.last_used: P3 (>= now - 1p) | Token active, organiser, last_used=2025-01-15 11:59:30, now=2025-01-15 12:00:00 | auth.authenticate_credentials('valid-key') | Trả về (token.user, token); giữ nguyên last_used; KHÔNG gọi token.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-130-BB-06` | Cận biên | token.last_used = timestamp - 61s (2025-01-15 11:58:59; ngay dưới biên -1 giây) | now = 2025-01-15 12:00:00, token active, organiser | auth.authenticate_credentials('k') | Cập nhật token.last_used = 2025-01-15 12:00:00, gọi token.save(update_fields=['last_used']), trả về (user, token) | Đúng như kết quả mong đợi | **Pass** |
| `V2-130-BB-07` | Biên | token.last_used = timestamp - 60s (2025-01-15 11:59:00; đúng biên timestamp - 1 phút) | now = 2025-01-15 12:00:00, token active, organiser | auth.authenticate_credentials('k') | Giữ nguyên token.last_used = 2025-01-15 11:59:00, KHÔNG gọi token.save(), trả về (user, token) | Đúng như kết quả mong đợi | **Pass** |
| `V2-130-BB-08` | Cận biên | token.last_used = timestamp - 59s (2025-01-15 11:59:01; ngay trên biên +1 giây) | now = 2025-01-15 12:00:00, token active, organiser | auth.authenticate_credentials('k') | Giữ nguyên token.last_used = 2025-01-15 11:59:01, KHÔNG gọi token.save(), trả về (user, token) | Đúng như kết quả mong đợi | **Pass** |
