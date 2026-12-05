# U315 · `MailTemplateSerializer.validate_subject` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/serializers/mail.py` (dòng 22–25)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U315_MailTemplateSerializer_validate_subject.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.instance | P1: MailTemplate hiện có; P2: None (tạo mới – dùng MailTemplate(event=self.event)) |  | không có biên số – chỉ phân hoạch |
| value (subject) | P1: không placeholder; P2: chỉ placeholder hợp lệ (vd {event_name}) | P3: placeholder không tồn tại; P4: cú pháp sai ({ lạc, có khoảng trắng trong {}) | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U315-BB-01 | instance: P2; value: P1 | Serializer tạo mới (instance=None), event có sẵn | value='Hello' | Trả về 'Hello' | Đúng như kết quả mong đợi | Pass |
| U315-BB-02 | instance: P1; value: P2 | Template role=accepted đã tồn tại (serializer có instance) | value='Welcome to {event_name}' | Trả về nguyên value | Đúng như kết quả mong đợi | Pass |
| U315-BB-03 | instance: P2; value: P3 | Serializer tạo mới | value='Hi {foo_bar}' | ValidationError 'Unknown placeholder! {foo_bar}' | Đúng như kết quả mong đợi | Pass |
| U315-BB-04 | instance: P2; value: P4 | Serializer tạo mới | value='Hi {event name' | ValidationError 'Invalid email template! Please check that you don’t have stray { or } ...' | Đúng như kết quả mong đợi | Pass |
