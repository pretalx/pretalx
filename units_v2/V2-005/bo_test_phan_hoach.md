# U045 · `activitylog_object_parts` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/log.py` (dòng 504–560)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U045_activitylog_object_parts.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `type(activitylog.content_object)`, `submission.state`, `Answer.submission`, `Input [activitylog] → link_text`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| type(activitylog.content_object) | P1: Submission; P2: SubmissionComment; P3: Review; P4: Question; P5: AnswerOption; P6: Answer; P7: CfP; P8: MailTemplate; P9: QueuedMail; P10: SpeakerProfile; P11: Event; P12: model khác có urls/orga_urls và __str__ riêng | P13: None hoặc model không có __str__ riêng/không có urls → ('','','') | không có biên số – chỉ phân hoạch |
| submission.state | P1: accepted/confirmed → 'Session'; P2: trạng thái khác → 'Proposal' | - | không có biên số – chỉ phân hoạch |
| Answer.submission | P1: có → url submission; P2: None → url question | - | không có biên số – chỉ phân hoạch |
| Input [activitylog] → link_text | P1: khác rỗng → escape; P2: rỗng → dùng url | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U045-BB-01 | type(activitylog.content_object): P1; submission.state: P2; link_text: P1 | Submission state='submitted' title='A <b>' | activitylog_object_parts(log) | Trả về ('Proposal', submission.orga_urls.base, 'A &lt;b&gt;') | Đúng như kết quả mong đợi | Pass |
| U045-BB-02 | type(activitylog.content_object): P1; submission.state: P1; link_text: P1 | Submission state='accepted' title='A' | activitylog_object_parts(log) | text=='Session' | Đúng như kết quả mong đợi | Pass |
| U045-BB-03 | type(activitylog.content_object): P2; submission.state: P1; link_text: P1 | SubmissionComment pk=7 của submission confirmed | activitylog_object_parts(log) | url==submission.orga_urls.comments+'#comment-7'; text 'Session'; link_text=escape(title) | Đúng như kết quả mong đợi | Pass |
| U045-BB-04 | type(activitylog.content_object): P3; submission.state: P2; link_text: P1 | Review của submission submitted | activitylog_object_parts(log) | url==submission.orga_urls.reviews; text 'Proposal' | Đúng như kết quả mong đợi | Pass |
| U045-BB-05 | type(activitylog.content_object): P4; link_text: P1 | Question question='Bio' | activitylog_object_parts(log) | ('Custom field', question.urls.base, 'Bio') | Đúng như kết quả mong đợi | Pass |
| U045-BB-06 | type(activitylog.content_object): P5; link_text: P1 | AnswerOption của question 'Size' | activitylog_object_parts(log) | ('Custom field', option.question.urls.base, 'Size') | Đúng như kết quả mong đợi | Pass |
| U045-BB-07 | type(activitylog.content_object): P6; Answer.submission: P1; link_text: P1 | Answer có submission, question 'Size' | activitylog_object_parts(log) | ('Response to custom field', submission.orga_urls.base, 'Size') | Đúng như kết quả mong đợi | Pass |
| U045-BB-08 | type(activitylog.content_object): P6; Answer.submission: P2 | Answer submission=None (câu hỏi speaker) | activitylog_object_parts(log) | url==question.urls.base | Đúng như kết quả mong đợi | Pass |
| U045-BB-09 | type(activitylog.content_object): P7 | CfP của event | activitylog_object_parts(log) | ('', cfp.urls.text, 'Call for Proposals') | Đúng như kết quả mong đợi | Pass |
| U045-BB-10 | type(activitylog.content_object): P8; link_text: P1 | MailTemplate subject='Welcome' | activitylog_object_parts(log) | ('Email template', template.urls.base, 'Welcome') | Đúng như kết quả mong đợi | Pass |
| U045-BB-11 | type(activitylog.content_object): P9; link_text: P2 | QueuedMail subject='' | activitylog_object_parts(log) | ('Email', mail.urls.base, mail.urls.base) — link_text rơi về url | Đúng như kết quả mong đợi | Pass |
| U045-BB-12 | type(activitylog.content_object): P10; link_text: P1 | SpeakerProfile tên hiển thị 'Jane' | activitylog_object_parts(log) | ('Speaker', profile.orga_urls.base, 'Jane') | Đúng như kết quả mong đợi | Pass |
| U045-BB-13 | type(activitylog.content_object): P11; link_text: P1 | Event name='DemoCon' | activitylog_object_parts(log) | ('Event', event.orga_urls.base, 'DemoCon') | Đúng như kết quả mong đợi | Pass |
| U045-BB-14 | type(activitylog.content_object): P12; link_text: P1 | content_object=Room 'Hall A' (có urls.base, __str__) | activitylog_object_parts(log) | ('', str(room.urls.base), 'Hall A') | Đúng như kết quả mong đợi | Pass |
| U045-BB-15 | type(activitylog.content_object): P13 | content_object=None (đối tượng đã xoá) | activitylog_object_parts(log) | Trả về ('', '', '') | Đúng như kết quả mong đợi | Pass |
