# Bộ kiểm thử Hộp đen hợp nhất — V2-173 (`AddSpeakerForm.add_speaker_to`)

- **File nguồn:** `src/pretalx/orga/forms/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_173_AddSpeakerForm_add_speaker_to.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.has_speaker_data`, `speaker.user_id (từ self._resolve_speaker(user))`, `self.cleaned_data.get('locale')`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.has_speaker_data` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: False → trả về None; P2: True → giải quyết và thêm diễn giả | không có | không có biên số – chỉ phân hoạch |
| `speaker.user_id (từ self._resolve_speaker(user))` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: có user_id (truthy) → gọi notify_speaker_added; P2: user_id là None → gọi self._send_invite_if_requested | không có | không có biên số – chỉ phân hoạch |
| `self.cleaned_data.get('locale')` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: chuỗi không rỗng (vd. 'de') → truyền locale='de'; P2: rỗng ('') hoặc không có → truyền locale=None | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-173-BB-01` | Phân hoạch | has_speaker_data: P1 | self.has_speaker_data = False | add_speaker_to(submission, user=u) | Trả về None, không gọi add_speaker | Đúng như kết quả mong đợi | **Pass** |
| `V2-173-BB-02` | Phân hoạch | has_speaker_data: P2; speaker.user_id: P1; locale: P1 | speaker = Speaker(user_id=10), cleaned_data={'locale': 'de'} | add_speaker_to(submission, user=u) | Gọi add_speaker(submission, speaker, log_user=u) và notify_speaker_added(submission, speaker, locale='de'), không gọi _send_invite_if_requested, trả về speaker | Đúng như kết quả mong đợi | **Pass** |
| `V2-173-BB-03` | Phân hoạch | has_speaker_data: P2; speaker.user_id: P1; locale: P2 | speaker = Speaker(user_id=11), cleaned_data={'locale': ''} | add_speaker_to(submission) | Gọi add_speaker(submission, speaker, log_user=None) và notify_speaker_added(submission, speaker, locale=None), trả về speaker | Đúng như kết quả mong đợi | **Pass** |
| `V2-173-BB-04` | Phân hoạch | has_speaker_data: P2; speaker.user_id: P2 | speaker = Speaker(user_id=None) | add_speaker_to(submission, user=u) | Gọi add_speaker(submission, speaker, log_user=u) và _send_invite_if_requested(speaker, submission=submission, user=u), không gọi notify_speaker_added, trả về speaker | Đúng như kết quả mong đợi | **Pass** |
