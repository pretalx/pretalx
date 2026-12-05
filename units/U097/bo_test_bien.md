# U097 · `MailDetailForm.save` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/interfaces/forms/queued_mail.py` (dòng 48–76)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U097_MailDetailForm_save.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U097-BB-06 | Biên | to: 1 địa chỉ khớp speaker | speaker S email 's@x.org' trong event | to='S@X.org ' | S được thêm vào obj.to_speakers; obj.to=='' | Đúng như kết quả mong đợi | Pass |
| U097-BB-07 | Biên | to: 0 địa chỉ | mail.to='a@x.org' ban đầu, có sẵn 1 to_speakers (gửi lại không đổi) | to='' | obj.to==''; to_speakers không đổi (không thêm) | Đúng như kết quả mong đợi | Pass |
| U097-BB-08 | Cận biên | to: 2 địa chỉ, 1 khớp, 1 không | S email 's@x.org' | to='s@x.org, other@y.org' | to_speakers chứa S; obj.to=='other@y.org'; obj được save | Đúng như kết quả mong đợi | Pass |
