# U097 · `MailDetailForm.save` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/interfaces/forms/queued_mail.py` (dòng 48–76)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U097_MailDetailForm_save.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| changed_data chứa 'text' | P1: có → text_html=None; P2: không | - | không có biên số – chỉ phân hoạch |
| changed_data chứa 'to' | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |
| địa chỉ trong 'to' | P1: rỗng; P2: khớp speaker của event (chuyển vào to_speakers); P3: không khớp (giữ trong to); P4: trùng/hoa-thường/khoảng trắng | - | số địa chỉ: 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U097-BB-01 | changed_data chứa 'text': P1; changed_data chứa 'to': P1; địa chỉ trong 'to': P1 | mail DRAFT text='A', text_html='<p>A</p>', to='a@x.org', có sẵn 1 to_speakers (gửi lại không đổi, vì to rỗng và không có người nhận thì form báo lỗi) | POST text='B', to='' | obj.text=='B'; obj.text_html is None; obj.to==''; to_speakers không đổi (không thêm) | Đúng như kết quả mong đợi | Pass |
| U097-BB-02 | changed_data chứa 'text': P2; changed_data chứa 'to': P2 | mail DRAFT text='A', text_html='<p>A</p>' | POST dữ liệu giống initial | obj.text_html giữ '<p>A</p>'; to/to_speakers không đổi | Đúng như kết quả mong đợi | Pass |
| U097-BB-03 | changed_data chứa 'text': P2; changed_data chứa 'to': P1; địa chỉ trong 'to': P2 | mail text_html='<p>A</p>'; speaker S email 's@x.org' trong event | POST text không đổi, to='s@x.org' | S được thêm vào obj.to_speakers; obj.to==''; text_html giữ '<p>A</p>' | Đúng như kết quả mong đợi | Pass |
| U097-BB-04 | changed_data chứa 'text': P1; changed_data chứa 'to': P1; địa chỉ trong 'to': P3 | mail text='A', to=''; không speaker nào có email 'other@y.org' | POST text='B', to='other@y.org' | obj.to=='other@y.org'; to_speakers không đổi; obj.text_html is None | Đúng như kết quả mong đợi | Pass |
| U097-BB-05 | changed_data chứa 'text': P2; changed_data chứa 'to': P1; địa chỉ trong 'to': P4 | không có speaker khớp | POST to='A@y.org, a@y.org ' | obj.to=='a@y.org' (khử trùng, lowercase, strip) | Đúng như kết quả mong đợi | Pass |
