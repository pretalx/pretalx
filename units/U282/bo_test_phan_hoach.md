# U282 · `EventWizardOrganiserForm.submitted_organiser` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/interfaces/forms/event.py` (dòng 504–512)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U282_EventWizardOrganiserForm_submitted_organiser.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| is_bound | P1: False; P2: True | - | không có biên số – chỉ phân hoạch |
| data['<prefix>-organiser'] | P1: pk organiser hợp lệ trong queryset | P2: thiếu/rỗng; P3: pk không tồn tại/không nằm trong queryset | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U282-BB-01 | is_bound: P2; data['<prefix>-organiser']: P1 | organiser O (pk=3) thuộc queryset của field | data={'organiser': '3'} | Trả về đối tượng Organiser O | Đúng như kết quả mong đợi | Pass |
| U282-BB-02 | is_bound: P1 | form không có data | EventWizardOrganiserForm(user=u) | submitted_organiser() is None | Đúng như kết quả mong đợi | Pass |
| U282-BB-03 | is_bound: P2; data['<prefix>-organiser']: P2 | - | data={} | None (ValidationError required bị nuốt) | Đúng như kết quả mong đợi | Pass |
| U282-BB-04 | is_bound: P2; data['<prefix>-organiser']: P3 | organiser pk=999 không tồn tại | data={'organiser':'999'} | None | Đúng như kết quả mong đợi | Pass |
