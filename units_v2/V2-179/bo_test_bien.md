# V2-179 · `MailDelete.post` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/mails.py` (dòng 250–276)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_179_MailDelete_post.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-179-BB-04 | Biên | `mail_count == 0` (min=0, rỗng) | `self.action_back_url="/back/"` | `self.queryset=[]` | `messages.error`, không gọi `messages.success`, redirect `"/back/"` | Đúng như kết quả mong đợi | Pass |
| V2-179-BB-05 | Cận biên | `mail_count == 1` (`min+1`, biên số ít) | `self.action_back_url="/back/"` | `self.queryset=[m1]` | Xóa 1 mail, `messages.success(..., "The email has been discarded.")`, redirect `"/back/"` | Đúng như kết quả mong đợi | Pass |
| V2-179-BB-06 | Cận biên | `mail_count == 2` (`min+2`, biên số nhiều) | `self.action_back_url="/back/"` | `self.queryset=[m1, m2]` | Xóa 2 mail, `messages.success(..., "2 emails have been discarded.")`, redirect `"/back/"` | Đúng như kết quả mong đợi | Pass |
