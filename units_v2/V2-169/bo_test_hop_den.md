# Kiểm thử Hộp đen hợp nhất — V2-169 (`EventForm.clean_custom_domain`)

- **File nguồn:** `src/pretalx/event/interfaces/forms/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_169_EventForm_clean_custom_domain.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.cleaned_data['custom_domain'] so với self.initial.get('custom_domain') | P1: không đổi sau chuẩn hóa → trả về value, bỏ qua DNS; P2: đổi sang domain mới hợp lệ; P3: xóa domain (đổi sang rỗng/None) | P4: đổi sang domain không hợp lệ (validate_custom_domain ném ValidationError) |
| Trạng thái trỏ DNS (custom_domain_points_to_site) | P1: True (đã trỏ tới SITE_HOST) → không có cảnh báo; P2: False (chưa trỏ tới SITE_HOST) → đặt self.custom_domain_warning | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-169-BB-01` | Phân hoạch | domain: P1 | initial={'custom_domain': 'https://conf.example.com/'} | cleaned_data={'custom_domain': 'https://conf.example.com'} | Trả về 'https://conf.example.com', không gọi validate_custom_domain, không đặt custom_domain_warning | Đúng như kết quả mong đợi | **Pass** |
| `V2-169-BB-02` | Phân hoạch | domain: P2; DNS: P1 | initial={}, custom_domain_points_to_site trả về True | cleaned_data={'custom_domain': 'https://new.example.com'} | Trả về 'https://new.example.com', không đặt custom_domain_warning | Đúng như kết quả mong đợi | **Pass** |
| `V2-169-BB-03` | Phân hoạch | domain: P2; DNS: P2 | initial={}, custom_domain_points_to_site trả về False | cleaned_data={'custom_domain': 'https://unpointed.example.com'} | Trả về 'https://unpointed.example.com', self.custom_domain_warning chứa domain và settings.SITE_HOST | Đúng như kết quả mong đợi | **Pass** |
| `V2-169-BB-04` | Phân hoạch | domain: P3 | initial={'custom_domain': 'https://old.example.com'} | cleaned_data={'custom_domain': ''} | Trả về '' (hoặc None theo normalize), không gọi custom_domain_points_to_site, không đặt custom_domain_warning | Đúng như kết quả mong đợi | **Pass** |
| `V2-169-BB-05` | Phân hoạch | domain: P4 | initial={}, validate_custom_domain ném ValidationError | cleaned_data={'custom_domain': 'http://localhost'} | Ném ValidationError | Đúng như kết quả mong đợi | **Pass** |
