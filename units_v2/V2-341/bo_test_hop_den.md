# Kiểm thử Hộp đen hợp nhất — V2-341 (`ComposeTeamsMail.form_valid`)

- **File nguồn:** `src/pretalx/orga/views/mails.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_341_ComposeTeamsMail_form_valid.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.request.POST.get("action") | P1: "preview" → ủy quyền cho super().form_valid(form); P2: khác "preview" (vd "send" hoặc không có khóa "action") → lưu form, gắn thông báo và chuyển hướng | Không có (mọi chuỗi khác "preview" đều đi nhánh gửi email) |
| Form (form.save()) | P1: trả về danh sách có email đã gửi (vd 2 email); P2: trả về danh sách rỗng ([]) | Không có (giả định form đã qua kiểm tra hợp lệ) |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-341-BB-01` | Phân hoạch | action: P1 | super().form_valid trả về HttpResponse("preview") | POST={"action": "preview"}, form hợp lệ | Trả về response từ super().form_valid(form); không gọi form.save(), không gọi messages.success | Đúng như kết quả mong đợi | **Pass** |
| `V2-341-BB-02` | Phân hoạch | action: P2 ("send"); form: P1 | form.save() trả về [m1, m2]; get_success_url() trả về "/orga/mails/" | POST={"action": "send"}, form hợp lệ | Gọi form.save(), gắn messages.success "2 emails have been sent.", trả về redirect tới "/orga/mails/" (302) | Đúng như kết quả mong đợi | **Pass** |
| `V2-341-BB-03` | Phân hoạch | action: P2 (thiếu khóa "action"); form: P2 | form.save() trả về []; get_success_url() trả về "/orga/mails/" | POST={}, form hợp lệ | Gọi form.save(), gắn messages.success "0 emails have been sent.", trả về redirect tới "/orga/mails/" (302) | Đúng như kết quả mong đợi | **Pass** |
