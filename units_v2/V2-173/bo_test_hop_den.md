# Kiểm thử Hộp đen hợp nhất — V2-173 (`AddSpeakerForm.add_speaker_to`)

- **File nguồn:** `src/pretalx/orga/forms/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_173_AddSpeakerForm_add_speaker_to.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.has_speaker_data | P1: False → trả về None; P2: True → giải quyết và thêm diễn giả | không có |
| Speaker.user_id (từ self._resolve_speaker(user)) | P1: có user_id (truthy) → gọi notify_speaker_added; P2: user_id là None → gọi self._send_invite_if_requested | không có |
| Self.cleaned_data.get('locale') | P1: chuỗi không rỗng (vd. 'de') → truyền locale='de'; P2: rỗng ('') hoặc không có → truyền locale=None | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-173-BB-01` | Phân hoạch | has_speaker_data: P1 | self.has_speaker_data = False | add_speaker_to(submission, user=u) | Trả về None, không gọi add_speaker | Đúng như kết quả mong đợi | **Pass** |
| `V2-173-BB-02` | Phân hoạch | has_speaker_data: P2; speaker.user_id: P1; locale: P1 | speaker = Speaker(user_id=10), cleaned_data={'locale': 'de'} | add_speaker_to(submission, user=u) | Gọi add_speaker(submission, speaker, log_user=u) và notify_speaker_added(submission, speaker, locale='de'), không gọi _send_invite_if_requested, trả về speaker | Đúng như kết quả mong đợi | **Pass** |
| `V2-173-BB-03` | Phân hoạch | has_speaker_data: P2; speaker.user_id: P1; locale: P2 | speaker = Speaker(user_id=11), cleaned_data={'locale': ''} | add_speaker_to(submission) | Gọi add_speaker(submission, speaker, log_user=None) và notify_speaker_added(submission, speaker, locale=None), trả về speaker | Đúng như kết quả mong đợi | **Pass** |
| `V2-173-BB-04` | Phân hoạch | has_speaker_data: P2; speaker.user_id: P2 | speaker = Speaker(user_id=None) | add_speaker_to(submission, user=u) | Gọi add_speaker(submission, speaker, log_user=u) và _send_invite_if_requested(speaker, submission=submission, user=u), không gọi notify_speaker_added, trả về speaker | Đúng như kết quả mong đợi | **Pass** |
