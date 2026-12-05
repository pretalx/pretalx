# Bộ kiểm thử Hộp đen hợp nhất — V2-169 (`EventForm.clean_custom_domain`)

- **File nguồn:** `src/pretalx/event/interfaces/forms/event.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_169_EventForm_clean_custom_domain.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.cleaned_data['custom_domain'] so với self.initial.get('custom_domain')`, `trạng thái trỏ DNS (custom_domain_points_to_site)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.cleaned_data['custom_domain'] so với self.initial.get('custom_domain')` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: không đổi sau chuẩn hóa → trả về value, bỏ qua DNS; P2: đổi sang domain mới hợp lệ; P3: xóa domain (đổi sang rỗng/None) | P4: đổi sang domain không hợp lệ (validate_custom_domain ném ValidationError) | không có biên số – chỉ phân hoạch |
| `trạng thái trỏ DNS (custom_domain_points_to_site)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True (đã trỏ tới SITE_HOST) → không có cảnh báo; P2: False (chưa trỏ tới SITE_HOST) → đặt self.custom_domain_warning | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-169-BB-01` | Phân hoạch | domain: P1 | initial={'custom_domain': 'https://conf.example.com/'} | cleaned_data={'custom_domain': 'https://conf.example.com'} | Trả về 'https://conf.example.com', không gọi validate_custom_domain, không đặt custom_domain_warning | Đúng như kết quả mong đợi | **Pass** |
| `V2-169-BB-02` | Phân hoạch | domain: P2; DNS: P1 | initial={}, custom_domain_points_to_site trả về True | cleaned_data={'custom_domain': 'https://new.example.com'} | Trả về 'https://new.example.com', không đặt custom_domain_warning | Đúng như kết quả mong đợi | **Pass** |
| `V2-169-BB-03` | Phân hoạch | domain: P2; DNS: P2 | initial={}, custom_domain_points_to_site trả về False | cleaned_data={'custom_domain': 'https://unpointed.example.com'} | Trả về 'https://unpointed.example.com', self.custom_domain_warning chứa domain và settings.SITE_HOST | Đúng như kết quả mong đợi | **Pass** |
| `V2-169-BB-04` | Phân hoạch | domain: P3 | initial={'custom_domain': 'https://old.example.com'} | cleaned_data={'custom_domain': ''} | Trả về '' (hoặc None theo normalize), không gọi custom_domain_points_to_site, không đặt custom_domain_warning | Đúng như kết quả mong đợi | **Pass** |
| `V2-169-BB-05` | Phân hoạch | domain: P4 | initial={}, validate_custom_domain ném ValidationError | cleaned_data={'custom_domain': 'http://localhost'} | Ném ValidationError | Đúng như kết quả mong đợi | **Pass** |
