# Bộ kiểm thử Hộp đen hợp nhất — V2-341 (`ComposeTeamsMail.form_valid`)

- **File nguồn:** `src/pretalx/orga/views/mails.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_341_ComposeTeamsMail_form_valid.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.request.POST.get("action")`, `form (form.save())`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.request.POST.get("action")` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: "preview" → ủy quyền cho super().form_valid(form); P2: khác "preview" (vd "send" hoặc không có khóa "action") → lưu form, gắn thông báo và chuyển hướng | Không có (mọi chuỗi khác "preview" đều đi nhánh gửi email) | không có biên số – chỉ phân hoạch |
| `form (form.save())` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: trả về danh sách có email đã gửi (vd 2 email); P2: trả về danh sách rỗng ([]) | Không có (giả định form đã qua kiểm tra hợp lệ) | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-341-BB-01` | Phân hoạch | action: P1 | super().form_valid trả về HttpResponse("preview") | POST={"action": "preview"}, form hợp lệ | Trả về response từ super().form_valid(form); không gọi form.save(), không gọi messages.success | Đúng như kết quả mong đợi | **Pass** |
| `V2-341-BB-02` | Phân hoạch | action: P2 ("send"); form: P1 | form.save() trả về [m1, m2]; get_success_url() trả về "/orga/mails/" | POST={"action": "send"}, form hợp lệ | Gọi form.save(), gắn messages.success "2 emails have been sent.", trả về redirect tới "/orga/mails/" (302) | Đúng như kết quả mong đợi | **Pass** |
| `V2-341-BB-03` | Phân hoạch | action: P2 (thiếu khóa "action"); form: P2 | form.save() trả về []; get_success_url() trả về "/orga/mails/" | POST={}, form hợp lệ | Gọi form.save(), gắn messages.success "0 emails have been sent.", trả về redirect tới "/orga/mails/" (302) | Đúng như kết quả mong đợi | **Pass** |
