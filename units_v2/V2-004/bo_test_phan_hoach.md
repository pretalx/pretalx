# U019 · `merge_speaker_profiles` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/domain/profile.py` (dòng 172–244)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U019_merge_speaker_profiles.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `choices[field] cho name/biography/email/locale`, `internal_notes`, `has_arrived`, `choices['picture'] & ảnh`, `choices['availability']`, `answers (choice question_<id>)`, `SpeakerRole của merged`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| choices[field] cho name/biography/email/locale | P1: 'merged' (lấy từ merged); P2: 'survivor'/thiếu (giữ) | - | không có biên số – chỉ phân hoạch |
| internal_notes | P1: merged có & survivor có (nối '\n\n'); P2: chỉ merged có; P3: merged rỗng | - | không có biên số – chỉ phân hoạch |
| has_arrived | P1: merged True & survivor False; P2: các trường hợp khác | - | không có biên số – chỉ phân hoạch |
| choices['picture'] & ảnh | P1: 'merged' và merged có ảnh; P2: khác/merged không ảnh | - | không có biên số – chỉ phân hoạch |
| choices['availability'] | P1: 'merged'; P2: khác | - | không có biên số – chỉ phân hoạch |
| answers (choice question_<id>) | P1: 'merged'; P2: None và survivor chưa có; P3: None và survivor đã có; P4: 'survivor' | - | không có biên số – chỉ phân hoạch |
| SpeakerRole của merged | P1: submission chung với survivor (xóa role); P2: submission riêng (chuyển) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U019-BB-01 | choices[field] cho name/biography/email/locale: P1; internal_notes: P1; has_arrived: P1; choices['picture'] & ảnh: P1; choices['availability']: P1; answers (choice question_<id>): P1; SpeakerRole của merged: P1 | merged: name='M', internal_notes='m', has_arrived=True, ảnh pm, 2 availability, answer q1, role ở S1; survivor: name='S', internal_notes='s', has_arrived=False, ảnh ps, 1 availability, answer q1, role ở S1 | choices={'name':'merged','picture':'merged','availability':'merged','question_1':'merged'} | survivor.name=='M'; internal_notes=='s\n\nm'; has_arrived True; survivor.profile_picture==pm, merged.profile_picture None, ps.updated được bump, adopt_profile_picture gọi; availability cũ của survivor bị xóa, 2 availability của merged chuyển sang survivor; answer q1 của survivor bị xóa, answer merged chuyển speaker=survivor; role merged ở S1 bị xóa; merged bị xóa; log 'pretalx.speaker.merge' data có merged_code, choices, internal_notes_merged=True, has_arrived_merged=True | Đúng như kết quả mong đợi | Pass |
| U019-BB-02 | choices[field] cho name/biography/email/locale: P2; internal_notes: P2; has_arrived: P2; choices['picture'] & ảnh: P2; choices['availability']: P2; answers (choice question_<id>): P2; SpeakerRole của merged: P2 | merged: name='M', internal_notes='m', has_arrived=False, ảnh pm, 2 availability, answer q2, role ở S2 riêng; survivor: name='S', internal_notes='', has_arrived=False, 1 availability, không answer q2 | choices={} | survivor.name=='S'; internal_notes=='m'; has_arrived False, log không có has_arrived_merged; survivor giữ ảnh, pm.updated được bump để dọn file; availability của merged bị xóa, survivor giữ 1; answer q2 chuyển sang survivor; role S2 chuyển speaker=survivor; feedback và mail của merged trỏ về survivor | Đúng như kết quả mong đợi | Pass |
| U019-BB-03 | choices[field] cho name/biography/email/locale: P2; internal_notes: P3; choices['availability']: P2; answers (choice question_<id>): P3 | merged.internal_notes=''; cả hai trả lời q1 | choices={} | Notes survivor giữ nguyên; log_data không có 'internal_notes_merged'; answer của merged bị xóa, survivor giữ answer q1 | Đúng như kết quả mong đợi | Pass |
| U019-BB-04 | choices[field] cho name/biography/email/locale: P2; choices['availability']: P2; answers (choice question_<id>): P4 | chỉ merged trả lời q3 | choices={'question_3':'survivor'} | Answer q3 của merged bị xóa; survivor không có answer q3 | Đúng như kết quả mong đợi | Pass |
