# U032 · `LogMixin.log_action` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/models/mixins.py` (dòng 71–120)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U032_LogMixin_log_action.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U032-BB-08 | Biên | old_data/new_data: P3 / số changes = 0; data: P1 (None) | Submission đã lưu | sub.log_action('.update', old_data={'title':'A'}, new_data={'title':'A'}) | Trả về None; không tạo log | Đúng như kết quả mong đợi | Pass |
| U032-BB-09 | Biên | old_data/new_data: số changes = 0; data: P2 | Submission đã lưu | sub.log_action('.update', data={'note':'x'}, old_data={'t':'A'}, new_data={'t':'A'}) | Tạo log với data=={'note':'x'} (không có khóa 'changes') | Đúng như kết quả mong đợi | Pass |
| U032-BB-10 | Cận biên | old_data/new_data: số changes = 1 | Submission đã lưu | sub.log_action('.update', old_data={'title':'A'}, new_data={'title':'B'}) | ActivityLog.data=={'changes':{'title':{'old':'A','new':'B'}}} | Đúng như kết quả mong đợi | Pass |
