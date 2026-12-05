# Kiểm thử Hộp đen hợp nhất — V2-004 (`merge_speaker_profiles`)

- **File nguồn:** `src/pretalx/person/domain/profile.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_004_merge_speaker_profiles.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Choices[field] cho name/biography/email/locale | P1: 'merged' (lấy từ merged); P2: 'survivor'/thiếu (giữ) | — |
| Internal_notes | P1: merged có & survivor có (nối '\n\n'); P2: chỉ merged có; P3: merged rỗng | — |
| Has_arrived | P1: merged True & survivor False; P2: các trường hợp khác | — |
| Choices['picture'] & ảnh | P1: 'merged' và merged có ảnh; P2: khác/merged không ảnh | — |
| Choices['availability'] | P1: 'merged'; P2: khác | — |
| Answers (choice question_<id>) | P1: 'merged'; P2: None và survivor chưa có; P3: None và survivor đã có; P4: 'survivor' | — |
| SpeakerRole của merged | P1: submission chung với survivor (xóa role); P2: submission riêng (chuyển) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U019-BB-01` | Phân hoạch | choices[field] cho name/biography/email/locale: P1; internal_notes: P1; has_arrived: P1; choices['picture'] & ảnh: P1; choices['availability']: P1; answers (choice question_<id>): P1; SpeakerRole của merged: P1 | merged: name='M', internal_notes='m', has_arrived=True, ảnh pm, 2 availability, answer q1, role ở S1; survivor: name='S', internal_notes='s', has_arrived=False, ảnh ps, 1 availability, answer q1, role ở S1 | choices={'name':'merged','picture':'merged','availability':'merged','question_1':'merged'} | survivor.name=='M'; internal_notes=='s\n\nm'; has_arrived True; survivor.profile_picture==pm, merged.profile_picture None, ps.updated được bump, adopt_profile_picture gọi; availability cũ của survivor bị xóa, 2 availability của merged chuyển sang survivor; answer q1 của survivor bị xóa, answer merged chuyển speaker=survivor; role merged ở S1 bị xóa; merged bị xóa; log 'pretalx.speaker.merge' data có merged_code, choices, internal_notes_merged=True, has_arrived_merged=True | Đúng như kết quả mong đợi | **Pass** |
| `U019-BB-02` | Phân hoạch | choices[field] cho name/biography/email/locale: P2; internal_notes: P2; has_arrived: P2; choices['picture'] & ảnh: P2; choices['availability']: P2; answers (choice question_<id>): P2; SpeakerRole của merged: P2 | merged: name='M', internal_notes='m', has_arrived=False, ảnh pm, 2 availability, answer q2, role ở S2 riêng; survivor: name='S', internal_notes='', has_arrived=False, 1 availability, không answer q2 | choices={} | survivor.name=='S'; internal_notes=='m'; has_arrived False, log không có has_arrived_merged; survivor giữ ảnh, pm.updated được bump để dọn file; availability của merged bị xóa, survivor giữ 1; answer q2 chuyển sang survivor; role S2 chuyển speaker=survivor; feedback và mail của merged trỏ về survivor | Đúng như kết quả mong đợi | **Pass** |
| `U019-BB-03` | Phân hoạch | choices[field] cho name/biography/email/locale: P2; internal_notes: P3; choices['availability']: P2; answers (choice question_<id>): P3 | merged.internal_notes=''; cả hai trả lời q1 | choices={} | Notes survivor giữ nguyên; log_data không có 'internal_notes_merged'; answer của merged bị xóa, survivor giữ answer q1 | Đúng như kết quả mong đợi | **Pass** |
| `U019-BB-04` | Phân hoạch | choices[field] cho name/biography/email/locale: P2; choices['availability']: P2; answers (choice question_<id>): P4 | chỉ merged trả lời q3 | choices={'question_3':'survivor'} | Answer q3 của merged bị xóa; survivor không có answer q3 | Đúng như kết quả mong đợi | **Pass** |
