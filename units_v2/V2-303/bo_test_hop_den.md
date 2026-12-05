# Bộ kiểm thử Hộp đen hợp nhất — V2-303 (`queued_mail_filters`)

- **File nguồn:** `src/pretalx/mail/interfaces/filters.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_303_queued_mail_filters.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `context (context.get("sent"))`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `context (context.get("sent"))` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: thiếu khóa "sent" hoặc context["sent"] falsy (False, None) → bao gồm cả MailStatusFilter; P2: context["sent"] truthy (True) → bỏ qua MailStatusFilter | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-303-BB-01` | Phân hoạch | context: P1 (thiếu "sent") | không có | queued_mail_filters({}) | Trả về list 3 bộ lọc: [SearchFilter, MailStatusFilter, MailTrackFilter] với tham số chuẩn | Đúng như kết quả mong đợi | **Pass** |
| `V2-303-BB-02` | Phân hoạch | context: P1 (sent=False) | không có | queued_mail_filters({"sent": False}) | Trả về list 3 bộ lọc: [SearchFilter, MailStatusFilter, MailTrackFilter] | Đúng như kết quả mong đợi | **Pass** |
| `V2-303-BB-03` | Phân hoạch | context: P2 (sent=True) | không có | queued_mail_filters({"sent": True}) | Trả về list 2 bộ lọc: [SearchFilter, MailTrackFilter] (không có MailStatusFilter) | Đúng như kết quả mong đợi | **Pass** |
