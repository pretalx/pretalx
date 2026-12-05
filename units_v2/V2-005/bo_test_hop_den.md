# Bộ kiểm thử Hộp đen hợp nhất — V2-005 (`activitylog_object_parts`)

- **File nguồn:** `src/pretalx/common/log.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_005_activitylog_object_parts.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `type(activitylog.content_object)`, `submission.state`, `Answer.submission`, `Input [activitylog] → link_text`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `type(activitylog.content_object)` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: Submission; P2: SubmissionComment; P3: Review; P4: Question; P5: AnswerOption; P6: Answer; P7: CfP; P8: MailTemplate; P9: QueuedMail; P10: SpeakerProfile; P11: Event; P12: model khác có urls/orga_urls và __str__ riêng | P13: None hoặc model không có __str__ riêng/không có urls → ('','','') | không có biên số – chỉ phân hoạch |
| `submission.state` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: accepted/confirmed → 'Session'; P2: trạng thái khác → 'Proposal' | - | không có biên số – chỉ phân hoạch |
| `Answer.submission` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có → url submission; P2: None → url question | - | không có biên số – chỉ phân hoạch |
| `Input [activitylog] → link_text` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: khác rỗng → escape; P2: rỗng → dùng url | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (15 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U045-BB-01` | Phân hoạch | type(activitylog.content_object): P1; submission.state: P2; link_text: P1 | Submission state='submitted' title='A <b>' | activitylog_object_parts(log) | Trả về ('Proposal', submission.orga_urls.base, 'A &lt;b&gt;') | Đúng như kết quả mong đợi | **Pass** |
| `U045-BB-02` | Phân hoạch | type(activitylog.content_object): P1; submission.state: P1; link_text: P1 | Submission state='accepted' title='A' | activitylog_object_parts(log) | text=='Session' | Đúng như kết quả mong đợi | **Pass** |
| `U045-BB-03` | Phân hoạch | type(activitylog.content_object): P2; submission.state: P1; link_text: P1 | SubmissionComment pk=7 của submission confirmed | activitylog_object_parts(log) | url==submission.orga_urls.comments+'#comment-7'; text 'Session'; link_text=escape(title) | Đúng như kết quả mong đợi | **Pass** |
| `U045-BB-04` | Phân hoạch | type(activitylog.content_object): P3; submission.state: P2; link_text: P1 | Review của submission submitted | activitylog_object_parts(log) | url==submission.orga_urls.reviews; text 'Proposal' | Đúng như kết quả mong đợi | **Pass** |
| `U045-BB-05` | Phân hoạch | type(activitylog.content_object): P4; link_text: P1 | Question question='Bio' | activitylog_object_parts(log) | ('Custom field', question.urls.base, 'Bio') | Đúng như kết quả mong đợi | **Pass** |
| `U045-BB-06` | Phân hoạch | type(activitylog.content_object): P5; link_text: P1 | AnswerOption của question 'Size' | activitylog_object_parts(log) | ('Custom field', option.question.urls.base, 'Size') | Đúng như kết quả mong đợi | **Pass** |
| `U045-BB-07` | Phân hoạch | type(activitylog.content_object): P6; Answer.submission: P1; link_text: P1 | Answer có submission, question 'Size' | activitylog_object_parts(log) | ('Response to custom field', submission.orga_urls.base, 'Size') | Đúng như kết quả mong đợi | **Pass** |
| `U045-BB-08` | Phân hoạch | type(activitylog.content_object): P6; Answer.submission: P2 | Answer submission=None (câu hỏi speaker) | activitylog_object_parts(log) | url==question.urls.base | Đúng như kết quả mong đợi | **Pass** |
| `U045-BB-09` | Phân hoạch | type(activitylog.content_object): P7 | CfP của event | activitylog_object_parts(log) | ('', cfp.urls.text, 'Call for Proposals') | Đúng như kết quả mong đợi | **Pass** |
| `U045-BB-10` | Phân hoạch | type(activitylog.content_object): P8; link_text: P1 | MailTemplate subject='Welcome' | activitylog_object_parts(log) | ('Email template', template.urls.base, 'Welcome') | Đúng như kết quả mong đợi | **Pass** |
| `U045-BB-11` | Phân hoạch | type(activitylog.content_object): P9; link_text: P2 | QueuedMail subject='' | activitylog_object_parts(log) | ('Email', mail.urls.base, mail.urls.base) — link_text rơi về url | Đúng như kết quả mong đợi | **Pass** |
| `U045-BB-12` | Phân hoạch | type(activitylog.content_object): P10; link_text: P1 | SpeakerProfile tên hiển thị 'Jane' | activitylog_object_parts(log) | ('Speaker', profile.orga_urls.base, 'Jane') | Đúng như kết quả mong đợi | **Pass** |
| `U045-BB-13` | Phân hoạch | type(activitylog.content_object): P11; link_text: P1 | Event name='DemoCon' | activitylog_object_parts(log) | ('Event', event.orga_urls.base, 'DemoCon') | Đúng như kết quả mong đợi | **Pass** |
| `U045-BB-14` | Phân hoạch | type(activitylog.content_object): P12; link_text: P1 | content_object=Room 'Hall A' (có urls.base, __str__) | activitylog_object_parts(log) | ('', str(room.urls.base), 'Hall A') | Đúng như kết quả mong đợi | **Pass** |
| `U045-BB-15` | Phân hoạch | type(activitylog.content_object): P13 | content_object=None (đối tượng đã xoá) | activitylog_object_parts(log) | Trả về ('', '', '') | Đúng như kết quả mong đợi | **Pass** |
