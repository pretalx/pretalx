# V2-340 · `ComposeMailBaseView.handle_task_success` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/mails.py` (dòng 446–459)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_340_ComposeMailBaseView_handle_task_success.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-340-BB-05 | Biên | `render_failures = 0` (biên không cảnh báo, P1) | Stub `super().handle_task_success` và `messages.warning` | `view.handle_task_success(request, {"render_failures": 0})` | Không gọi `messages.warning` | Đúng như kết quả mong đợi | Pass |
| V2-340-BB-06 | Cận biên | `render_failures = 1` (cận biên trên của `0` / biên số ít, P2) | Stub `super().handle_task_success` và `messages.warning` | `view.handle_task_success(request, {"render_failures": 1})` | Gọi `messages.warning(request, "Could not generate one email, most likely because the session has not been scheduled yet.")` | Đúng như kết quả mong đợi | Pass |
| V2-340-BB-07 | Cận biên | `render_failures = 2` (cận biên trên của `1` / biên số nhiều, P3) | Stub `super().handle_task_success` và `messages.warning` | `view.handle_task_success(request, {"render_failures": 2})` | Gọi `messages.warning(request, "Could not generate 2 emails, most likely because their sessions have not been scheduled yet.")` | Đúng như kết quả mong đợi | Pass |
