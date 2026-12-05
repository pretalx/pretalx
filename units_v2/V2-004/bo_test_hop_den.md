# Bộ kiểm thử Hộp đen hợp nhất — V2-004 (`merge_speaker_profiles`)

- **File nguồn:** `src/pretalx/person/domain/profile.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_004_merge_speaker_profiles.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `choices[field] cho name/biography/email/locale`, `internal_notes`, `has_arrived`, `choices['picture'] & ảnh`, `choices['availability']`, `answers (choice question_<id>)`, `SpeakerRole của merged`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `choices[field] cho name/biography/email/locale` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: 'merged' (lấy từ merged); P2: 'survivor'/thiếu (giữ) | - | không có biên số – chỉ phân hoạch |
| `internal_notes` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: merged có & survivor có (nối '\n\n'); P2: chỉ merged có; P3: merged rỗng | - | không có biên số – chỉ phân hoạch |
| `has_arrived` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: merged True & survivor False; P2: các trường hợp khác | - | không có biên số – chỉ phân hoạch |
| `choices['picture'] & ảnh` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: 'merged' và merged có ảnh; P2: khác/merged không ảnh | - | không có biên số – chỉ phân hoạch |
| `choices['availability']` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: 'merged'; P2: khác | - | không có biên số – chỉ phân hoạch |
| `answers (choice question_<id>)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: 'merged'; P2: None và survivor chưa có; P3: None và survivor đã có; P4: 'survivor' | - | không có biên số – chỉ phân hoạch |
| `SpeakerRole của merged` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: submission chung với survivor (xóa role); P2: submission riêng (chuyển) | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U019-BB-01` | Phân hoạch | choices[field] cho name/biography/email/locale: P1; internal_notes: P1; has_arrived: P1; choices['picture'] & ảnh: P1; choices['availability']: P1; answers (choice question_<id>): P1; SpeakerRole của merged: P1 | merged: name='M', internal_notes='m', has_arrived=True, ảnh pm, 2 availability, answer q1, role ở S1; survivor: name='S', internal_notes='s', has_arrived=False, ảnh ps, 1 availability, answer q1, role ở S1 | choices={'name':'merged','picture':'merged','availability':'merged','question_1':'merged'} | survivor.name=='M'; internal_notes=='s\n\nm'; has_arrived True; survivor.profile_picture==pm, merged.profile_picture None, ps.updated được bump, adopt_profile_picture gọi; availability cũ của survivor bị xóa, 2 availability của merged chuyển sang survivor; answer q1 của survivor bị xóa, answer merged chuyển speaker=survivor; role merged ở S1 bị xóa; merged bị xóa; log 'pretalx.speaker.merge' data có merged_code, choices, internal_notes_merged=True, has_arrived_merged=True | Đúng như kết quả mong đợi | **Pass** |
| `U019-BB-02` | Phân hoạch | choices[field] cho name/biography/email/locale: P2; internal_notes: P2; has_arrived: P2; choices['picture'] & ảnh: P2; choices['availability']: P2; answers (choice question_<id>): P2; SpeakerRole của merged: P2 | merged: name='M', internal_notes='m', has_arrived=False, ảnh pm, 2 availability, answer q2, role ở S2 riêng; survivor: name='S', internal_notes='', has_arrived=False, 1 availability, không answer q2 | choices={} | survivor.name=='S'; internal_notes=='m'; has_arrived False, log không có has_arrived_merged; survivor giữ ảnh, pm.updated được bump để dọn file; availability của merged bị xóa, survivor giữ 1; answer q2 chuyển sang survivor; role S2 chuyển speaker=survivor; feedback và mail của merged trỏ về survivor | Đúng như kết quả mong đợi | **Pass** |
| `U019-BB-03` | Phân hoạch | choices[field] cho name/biography/email/locale: P2; internal_notes: P3; choices['availability']: P2; answers (choice question_<id>): P3 | merged.internal_notes=''; cả hai trả lời q1 | choices={} | Notes survivor giữ nguyên; log_data không có 'internal_notes_merged'; answer của merged bị xóa, survivor giữ answer q1 | Đúng như kết quả mong đợi | **Pass** |
| `U019-BB-04` | Phân hoạch | choices[field] cho name/biography/email/locale: P2; choices['availability']: P2; answers (choice question_<id>): P4 | chỉ merged trả lời q3 | choices={'question_3':'survivor'} | Answer q3 của merged bị xóa; survivor không có answer q3 | Đúng như kết quả mong đợi | **Pass** |
