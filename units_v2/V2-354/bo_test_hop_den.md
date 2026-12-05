# Bộ kiểm thử Hộp đen hợp nhất — V2-354 (`SubmissionContent.new_speaker_form`)

- **File nguồn:** `src/pretalx/orga/views/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_354_SubmissionContent_new_speaker_form.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.submission`, `self.request.method`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.submission` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: falsy (None) → khởi tạo AddSpeakerForm; P2: truthy (có submission) → trả về None | không có | không có biên số – chỉ phân hoạch |
| `self.request.method` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: "POST" → truyền data=self.request.POST; P2: khác "POST" (ví dụ "GET") → truyền data=None | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-354-BB-01` | Phân hoạch | self.submission: P1; self.request.method: P1 | AddSpeakerForm được stub để ghi nhận tham số | self.submission=None, request.method="POST", request.POST={"speaker-email": "a@b.com"}, request.event=event | Trả về kết quả AddSpeakerForm(data=request.POST, event=event, prefix="speaker") | Đúng như kết quả mong đợi | **Pass** |
| `V2-354-BB-02` | Phân hoạch | self.submission: P1; self.request.method: P2 | AddSpeakerForm được stub để ghi nhận tham số | self.submission=None, request.method="GET", request.POST={"ignored": "1"}, request.event=event | Trả về kết quả AddSpeakerForm(data=None, event=event, prefix="speaker") | Đúng như kết quả mong đợi | **Pass** |
| `V2-354-BB-03` | Phân hoạch | self.submission: P2 | AddSpeakerForm được stub để kiểm tra không bị gọi | self.submission=SimpleNamespace(pk=1), request.method="POST", request.event=event | Trả về None, không gọi AddSpeakerForm | Đúng như kết quả mong đợi | **Pass** |
