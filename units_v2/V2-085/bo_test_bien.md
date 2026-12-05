# V2-085 · `OutboxSend.single_send` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/mails.py` (dòng 164–189)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_085_OutboxSend_single_send.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-085-BB-06 | Biên | `len(errors)` = 0 (min, P1) | `mail.state = DRAFT`, `errors = []`, `headers = {}` | `OutboxSend.single_send(view, request)` | Không có `messages.error`, gọi `send_draft`, ghi `messages.success`, redirect `302` | Đúng như kết quả mong đợi | Pass |
| V2-085-BB-07 | Cận biên | `len(errors)` = 1 (min+1, P2) | `mail.state = DRAFT`, `errors = ["Err 1"]` | `OutboxSend.single_send(view, request)` | Ghi đúng 1 `messages.error("Err 1")`, không gọi `send_draft`, redirect `302` | Đúng như kết quả mong đợi | Pass |
| V2-085-BB-08 | Cận biên | `len(errors)` = 2 (nhiều lỗi, P2) | `mail.state = DRAFT`, `errors = ["Err 1", "Err 2"]` | `OutboxSend.single_send(view, request)` | Ghi đúng 2 `messages.error` (`"Err 1"`, `"Err 2"`), không gọi `send_draft`, redirect `302` | Đúng như kết quả mong đợi | Pass |
