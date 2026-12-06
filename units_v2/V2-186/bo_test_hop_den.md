# Kiểm thử Hộp đen hợp nhất — V2-186 (`SpeakerInviteForm.clean`)

- **File nguồn:** `src/pretalx/person/interfaces/forms/profile.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_186_SpeakerInviteForm_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Tiêu đề thư mời (data["subject"]) | Độ dài chuỗi (bước nhảy 1 ký tự) | 20 ký tự | 0 (không thể < 0, bỏ qua kiểm tra), 1 (gọi kiểm tra) |
| Nội dung thư mời (data["text"]) | Độ dài chuỗi (bước nhảy 1 ký tự) | 50 ký tự | 0 (không thể < 0, bỏ qua kiểm tra), 1 (gọi kiểm tra) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Mẫu email (self.template).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Tiêu đề thư mời (data["subject"]) | P1: Chuỗi không rỗng hợp lệ (kiểm tra không bắt buộc liên kết mời); P2: Chuỗi rỗng, None hoặc vắng mặt (bỏ qua kiểm tra) | P3: Chuỗi không hợp lệ khiến validate_invitation_text báo lỗi (gắn lỗi vào trường subject) |
| Nội dung thư mời (data["text"]) | P1: Chuỗi không rỗng hợp lệ (kiểm tra bắt buộc có liên kết mời); P2: Chuỗi rỗng, None hoặc vắng mặt (bỏ qua kiểm tra) | P3: Chuỗi không hợp lệ khiến validate_invitation_text báo lỗi (gắn lỗi vào trường text) |
| Mẫu email (self.template) | P1: Đối tượng mẫu email hợp lệ dùng để lấy danh sách biến thay thế | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-186-BB-01` | Phân hoạch | data["subject"]: P1; data["text"]: P1 | super().clean() trả về {"subject": "Hello {name}", "text": "Join {url}"}; validate_invitation_text không lỗi | SpeakerInviteForm.clean(form) | Gọi validate_invitation_text cho "subject" (require_invitation_link=False) và "text" (require_invitation_link=True), không gọi add_error, trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-186-BB-02` | Phân hoạch | data["subject"]: P2; data["text"]: P2 | super().clean() trả về {"subject": "", "text": None} | SpeakerInviteForm.clean(form) | Không gọi validate_invitation_text, không gọi add_error, trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-186-BB-03` | Phân hoạch | data["subject"]: P3; data["text"]: P1 | super().clean() trả về {"subject": "Bad {x}", "text": "Join {url}"}; validate_invitation_text ném ValidationError cho "subject" | SpeakerInviteForm.clean(form) | Gọi add_error("subject", exc) đúng 1 lần, vẫn kiểm tra "text", trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-186-BB-04` | Phân hoạch | data["subject"]: P1; data["text"]: P3 | super().clean() trả về {"subject": "Hello", "text": "Missing link"}; validate_invitation_text ném ValidationError cho "text" | SpeakerInviteForm.clean(form) | Gọi add_error("text", exc) đúng 1 lần, trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-186-BB-05` | Phân hoạch | data["subject"]: P3; data["text"]: P3 | super().clean() trả về {"subject": "Bad1", "text": "Bad2"}; cả hai đều ném ValidationError | SpeakerInviteForm.clean(form) | Gọi add_error cho cả "subject" và "text", trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-186-BB-06` | Biên | len(data["subject"]) == 0, len(data["text"]) == 0 (min) | super().clean() trả về {"subject": "", "text": ""} | SpeakerInviteForm.clean(form) | Không gọi validate_invitation_text, trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-186-BB-07` | Cận biên | len(data["subject"]) == 1 (min+1), len(data["text"]) == 0 | super().clean() trả về {"subject": "a", "text": ""} | SpeakerInviteForm.clean(form) | Chỉ gọi validate_invitation_text("a", placeholders, require_invitation_link=False), trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-186-BB-08` | Cận biên | len(data["subject"]) == 0, len(data["text"]) == 1 (min+1) | super().clean() trả về {"subject": "", "text": "b"} | SpeakerInviteForm.clean(form) | Chỉ gọi validate_invitation_text("b", placeholders, require_invitation_link=True), trả về data | Đúng như kết quả mong đợi | **Pass** |
