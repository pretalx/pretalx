# V2-096 · `send_state_mail` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/submission.py` (dòng 383–404)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_096_send_state_mail.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 15`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-096-WB-01 | `START → 1 → 2 → 6 → 7 → EXIT` | L386→L387 (khớp); L394→thoát hàm (thoát vòng lặp) |
| P2 | V2-096-WB-02 | `START → 1 → 3 → 4 → 6 → 7 → 8 → 9 → 7 → EXIT ; START → 1 → 3 → 4 → 6 → 7 → 8 → 10 → 7 → EXIT` | L386→L388 (không khớp); L388→L389 (khớp); L394→L397 (lặp); L394→thoát hàm (thoát vòng lặp); L397→L398 (Đúng); L397→L399 (Sai) |
| P3 | V2-096-WB-03 | `START → 1 → 3 → 5 → EXIT` | L386→L388 (không khớp); L388→L390 (không khớp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-096-WB-01 | P1 | `test_c2_L386_match_accepted_L394_zero_speakers` | send_state_mail(_sub(SubmissionStates.ACCEPTED, [])) | mail_stubs.by_role.assert_called_once_with(mail_stubs.by_role.call_args.args[0], MailTemplateRoles.SUBMISSION…; mail_stubs.save_draft.assert_not_called() | L386→L387 (khớp); L394→thoát hàm (thoát vòng lặp) | Pass |
| V2-096-WB-02 | P2 | `test_c2_L386_no_L388_match_rejected_L394_loop_L397_both` | spk_skip = SimpleNamespace(user_id=None, effective_locale='en'); spk_send = SimpleNamespace(user_id=7, effective_locale='vi'); sub = _sub(SubmissionStates.REJECTED, [spk_skip, spk_send]) (+1 thiết lập) | mail_stubs.by_role.assert_called_once_with(sub.event, MailTemplateRoles.SUBMISSION_REJECT); mail_stubs.render.assert_called_once(); mail_stubs.save_draft.assert_called_once_with('MAIL', to_speakers=[spk_send], submissio… | L386→L388 (không khớp); L388→L389 (khớp); L394→L397 (lặp); L394→thoát hàm (thoát vòng lặp); L397→L398 (Đúng); L397→L399 (Sai) | Pass |
| V2-096-WB-03 | P3 | `test_c2_L388_no_default_case_returns` | Gọi `test_c2_L388_no_default_case_returns` | assert send_state_mail(_sub(SubmissionStates.WITHDRAWN, [])) is None; mail_stubs.by_role.assert_not_called() | L386→L388 (không khớp); L388→L390 (không khớp) | Pass |
