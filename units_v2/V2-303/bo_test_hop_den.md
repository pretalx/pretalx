# Kiểm thử Hộp đen hợp nhất — V2-303 (`queued_mail_filters`)

- **File nguồn:** `src/pretalx/mail/interfaces/filters.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_303_queued_mail_filters.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Context (context.get("sent")) | P1: thiếu khóa "sent" hoặc context["sent"] falsy (False, None) → bao gồm cả MailStatusFilter; P2: context["sent"] truthy (True) → bỏ qua MailStatusFilter | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-303-BB-01` | Phân hoạch | context: P1 (thiếu "sent") | không có | queued_mail_filters({}) | Trả về list 3 bộ lọc: [SearchFilter, MailStatusFilter, MailTrackFilter] với tham số chuẩn | Đúng như kết quả mong đợi | **Pass** |
| `V2-303-BB-02` | Phân hoạch | context: P1 (sent=False) | không có | queued_mail_filters({"sent": False}) | Trả về list 3 bộ lọc: [SearchFilter, MailStatusFilter, MailTrackFilter] | Đúng như kết quả mong đợi | **Pass** |
| `V2-303-BB-03` | Phân hoạch | context: P2 (sent=True) | không có | queued_mail_filters({"sent": True}) | Trả về list 2 bộ lọc: [SearchFilter, MailTrackFilter] (không có MailStatusFilter) | Đúng như kết quả mong đợi | **Pass** |
