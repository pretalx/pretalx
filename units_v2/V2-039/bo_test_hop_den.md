# Bộ kiểm thử Hộp đen hợp nhất — V2-039 (`SpeakerMergeForm.__init__`)

- **File nguồn:** `src/pretalx/person/interfaces/forms/profile.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_039_SpeakerMergeForm___init.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `giá trị các field MERGE_PROFILE_FIELDS`, `locale`, `profile_picture_id`, `availabilities`, `answers cho câu hỏi speaker active`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `giá trị các field MERGE_PROFILE_FIELDS` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có giá trị; P2: None → '' | - | không có biên số – chỉ phân hoạch |
| `locale` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: mã có trong named_locales → tên hiển thị; P2: mã không có → giữ nguyên | - | không có biên số – chỉ phân hoạch |
| `profile_picture_id` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: ít nhất một có; P2: cả hai không | - | không có biên số – chỉ phân hoạch |
| `availabilities` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: ít nhất một có; P2: cả hai rỗng | - | không có biên số – chỉ phân hoạch |
| `answers cho câu hỏi speaker active` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: một hoặc hai bên có; P2: không bên nào | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U037-BB-01` | Phân hoạch | giá trị các field MERGE_PROFILE_FIELDS: P1; locale: P1; profile_picture_id: P1; availabilities: P1; answers cho câu hỏi speaker active: P1 | event named_locales [('en','English'),('de','Deutsch')]; merged.name='M', merged.locale='de', merged có 1 availability, trả lời câu hỏi speaker active q1 'X'; survivor có ảnh, không availability, không trả lời q1 | SpeakerMergeForm(merged=m, survivor=s) | Mục name merged_value='M'; mục locale merged_value=='Deutsch'; biography kind 'markdown', name/email/locale kind 'text'; có mục 'picture' kind 'picture' merged_value None; có mục 'availability' merged_value list 1 phần tử, survivor_value []; có mục 'question_<q1.pk>' label=q1.question, merged_value='X', survivor_value='' | Đúng như kết quả mong đợi | **Pass** |
| `U037-BB-02` | Phân hoạch | giá trị các field MERGE_PROFILE_FIELDS: P2; locale: P2; profile_picture_id: P2; availabilities: P2; answers cho câu hỏi speaker active: P2 | survivor.name=None; merged.locale='fr' (không thuộc event); cả hai không ảnh, không availability; câu hỏi q2 active không ai trả lời | SpeakerMergeForm(merged=m, survivor=s) | items có đúng 4 mục name/biography/email/locale; mục name survivor_value=''; mục locale merged_value=='fr'; không có mục 'picture', 'availability', 'question_<q2.pk>' | Đúng như kết quả mong đợi | **Pass** |
