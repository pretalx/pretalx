# Kiểm thử Hộp đen hợp nhất — V2-004 (`merge_speaker_profiles`)

- **File nguồn:** `src/pretalx/person/domain/profile.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_004_merge_speaker_profiles.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Không có biến mang biên số | — | — | Chỉ áp dụng phân hoạch ở Mục 2 |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào**. Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Lựa chọn trường thông tin cơ bản (choices[field]) | P1: Chọn 'merged' (lấy từ hồ sơ bị gộp); P2: Chọn 'survivor' hoặc không truyền (giữ hồ sơ đích) | — |
| Ghi chú nội bộ của hồ sơ bị gộp | P1: Có nội dung; P2: Rỗng | — |
| Ghi chú nội bộ của hồ sơ đích | P1: Có nội dung (nối thêm bằng 2 dấu xuống dòng); P2: Rỗng (gán trực tiếp từ hồ sơ bị gộp) | — |
| Trạng thái đã đến của hồ sơ bị gộp (has_arrived) | P1: Đã đến (True) khi hồ sơ đích chưa đến; P2: Các trường hợp còn lại | — |
| Lựa chọn ảnh đại diện (choices['picture']) | P1: Chọn 'merged'; P2: Chọn 'survivor' hoặc không truyền | — |
| Ảnh đại diện của hồ sơ bị gộp | P1: Có ảnh đại diện; P2: Không có ảnh | — |
| Lựa chọn lịch rảnh (choices['availability']) | P1: Chọn 'merged' (thay bằng lịch rảnh hồ sơ bị gộp); P2: Chọn 'survivor' hoặc không truyền | — |
| Lựa chọn câu trả lời câu hỏi (choices['question_<id>']) | P1: Chọn 'merged'; P2: Không chọn và hồ sơ đích chưa trả lời; P3: Không chọn và hồ sơ đích đã trả lời; P4: Chọn 'survivor' | — |
| Vai trò diễn giả của hồ sơ bị gộp (SpeakerRole) | P1: Trùng bài nộp với hồ sơ đích (xóa vai trò); P2: Thuộc bài nộp riêng (chuyển sang hồ sơ đích) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-004-BB-01` | Phân hoạch | choices[field]: P1; Ghi chú hồ sơ bị gộp: P1; Ghi chú hồ sơ đích: P1; has_arrived: P1; choices['picture']: P1; Ảnh hồ sơ bị gộp: P1; choices['availability']: P1; choices['question_<id>']: P1; SpeakerRole: P1 | merged: name='M', internal_notes='m', has_arrived=True, ảnh pm, 2 availability, answer q1, role ở S1; survivor: name='S', internal_notes='s', has_arrived=False, ảnh ps, 1 availability, answer q1, role ở S1 | choices={'name':'merged','picture':'merged','availability':'merged','question_1':'merged'} | survivor.name=='M'; internal_notes=='s\n\nm'; has_arrived True; survivor.profile_picture==pm, merged.profile_picture None, ps.updated được bump, adopt_profile_picture gọi; availability cũ của survivor bị xóa, 2 availability của merged chuyển sang survivor; answer q1 của survivor bị xóa, answer merged chuyển speaker=survivor; role merged ở S1 bị xóa; merged bị xóa; log 'pretalx.speaker.merge' data có merged_code, choices, internal_notes_merged=True, has_arrived_merged=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-004-BB-02` | Phân hoạch | choices[field]: P2; Ghi chú hồ sơ bị gộp: P1; Ghi chú hồ sơ đích: P2; has_arrived: P2; choices['picture']: P2; Ảnh hồ sơ bị gộp: P1; choices['availability']: P2; choices['question_<id>']: P2; SpeakerRole: P2 | merged: name='M', internal_notes='m', has_arrived=False, ảnh pm, 2 availability, answer q2, role ở S2 riêng; survivor: name='S', internal_notes='', has_arrived=False, 1 availability, không answer q2 | choices={} | survivor.name=='S'; internal_notes=='m'; has_arrived False, log không có has_arrived_merged; survivor giữ ảnh, pm.updated được bump để dọn file; availability của merged bị xóa, survivor giữ 1; answer q2 chuyển sang survivor; role S2 chuyển speaker=survivor; feedback và mail của merged trỏ về survivor | Đúng như kết quả mong đợi | **Pass** |
| `V2-004-BB-03` | Phân hoạch | choices[field]: P2; Ghi chú hồ sơ bị gộp: P2; Ghi chú hồ sơ đích: P1; choices['availability']: P2; choices['question_<id>']: P3 | merged.internal_notes=''; cả hai trả lời q1 | choices={} | Notes survivor giữ nguyên; log_data không có 'internal_notes_merged'; answer của merged bị xóa, survivor giữ answer q1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-004-BB-04` | Phân hoạch | choices[field]: P2; choices['availability']: P2; choices['question_<id>']: P4 | chỉ merged trả lời q3 | choices={'question_3':'survivor'} | Answer q3 của merged bị xóa; survivor không có answer q3 | Đúng như kết quả mong đợi | **Pass** |
