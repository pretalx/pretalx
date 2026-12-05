# Kiểm thử Hộp đen hợp nhất — V2-354 (`SubmissionContent.new_speaker_form`)

- **File nguồn:** `src/pretalx/orga/views/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_354_SubmissionContent_new_speaker_form.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.submission | P1: falsy (None) → khởi tạo AddSpeakerForm; P2: truthy (có submission) → trả về None | không có |
| Self.request.method | P1: "POST" → truyền data=self.request.POST; P2: khác "POST" (ví dụ "GET") → truyền data=None | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-354-BB-01` | Phân hoạch | self.submission: P1; self.request.method: P1 | AddSpeakerForm được stub để ghi nhận tham số | self.submission=None, request.method="POST", request.POST={"speaker-email": "a@b.com"}, request.event=event | Trả về kết quả AddSpeakerForm(data=request.POST, event=event, prefix="speaker") | Đúng như kết quả mong đợi | **Pass** |
| `V2-354-BB-02` | Phân hoạch | self.submission: P1; self.request.method: P2 | AddSpeakerForm được stub để ghi nhận tham số | self.submission=None, request.method="GET", request.POST={"ignored": "1"}, request.event=event | Trả về kết quả AddSpeakerForm(data=None, event=event, prefix="speaker") | Đúng như kết quả mong đợi | **Pass** |
| `V2-354-BB-03` | Phân hoạch | self.submission: P2 | AddSpeakerForm được stub để kiểm tra không bị gọi | self.submission=SimpleNamespace(pk=1), request.method="POST", request.event=event | Trả về None, không gọi AddSpeakerForm | Đúng như kết quả mong đợi | **Pass** |
