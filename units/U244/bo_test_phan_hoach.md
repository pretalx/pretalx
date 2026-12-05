# U244 · `MailTemplateForm.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/interfaces/forms/template.py` (dòng 19–29)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U244_MailTemplateForm___init.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [self] → event (kwargs hoặc self.event) | P1: truyền qua kwargs; P2: có sẵn self.event (lớp con) | P3: không có → TypeError | không có biên số – chỉ phân hoạch |
| instance.event_id | P1: None (template mới) → gán event; P2: đã có | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U244-BB-01 | event (kwargs hoặc self.event): P1; instance.event_id: P1 | E.locales=['en','de'] | MailTemplateForm(event=E) | form.event==E; form.instance.event==E; fields['subject'].required==True; fields['text'].required==True; fields['subject'].widget.enabled_locales==['en','de'] | Đúng như kết quả mong đợi | Pass |
| U244-BB-02 | event (kwargs hoặc self.event): P2; instance.event_id: P2 | lớp con SubForm có thuộc tính event=E; template T thuộc E2 | SubForm(instance=T) | Không lỗi; form.event==E; form.instance.event vẫn là E2 (không ghi đè) | Đúng như kết quả mong đợi | Pass |
| U244-BB-03 | event (kwargs hoặc self.event): P3 | - | MailTemplateForm() | TypeError 'MailTemplateForm requires `event`' | Đúng như kết quả mong đợi | Pass |
