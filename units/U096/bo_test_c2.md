# U096 · `send_draft` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/send.py` (dòng 53–108)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U096_send_draft.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = 20`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U096-WB-01 | `START → 1 → 3 → 5 → 6 → 5 → 7 → 11 → 13 → 11 → EXIT` | L58→L61 (Sai); L61→L66 (Sai); L69→L70 (Đúng); L69→L72 (Sai); L72→L82 (Sai); L107→L108 (Đúng); L107→thoát hàm (Sai) |
| P2 | U096-WB-02 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 10 → EXIT` | L58→L61 (Sai); L61→L66 (Sai); L69→L70 (Đúng); L72→L77 (Đúng); L77→L80 (Sai) |
| P3 | U096-WB-03 | `START → 1 → 3 → 4 → EXIT` | L58→L61 (Sai); L61→L62 (Đúng) |
| P4 | U096-WB-04 | `START → 1 → 2 → EXIT` | L58→L59 (Đúng) |
| P5 | U096-WB-05 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 9 → EXIT` | L58→L61 (Sai); L61→L66 (Sai); L69→L70 (Đúng); L72→L77 (Đúng); L77→L78 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U096-WB-01 | P1 | Kịch bản dựng trong test: dispatches logs and fires post send with and without event | assert apply_calls == [{"args": [42], "ignore_result": True}]; assert mail_with_event.logged == [ ( "pretalx.mail.sent", { "person": requestor, "orga": False, "data": {"to_speakers": [(9, "ada@example.com")]}, }, ) ]; assert len(pre_calls) == 1; … (+1 assert) | L58→L61 (Sai); L61→L66 (Sai); L69→L70 (Đúng); L69→L72 (Sai); L72→L82 (Sai); L107→L108 (Đúng); L107→thoát hàm (Sai) | Pass |
| U096-WB-02 | P2 | sent_value='2025-01-01T00:00:00Z'; new_state=QueuedMailStates.SENT | assert mail.saved_updates == [] | L58→L61 (Sai); L61→L66 (Sai); L69→L70 (Đúng); L72→L77 (Đúng); L77→L80 (Sai) | Pass |
| U096-WB-03 | P3 | state=QueuedMailStates.SENDING | ném ValidationError | L58→L61 (Sai); L61→L62 (Đúng) | Pass |
| U096-WB-04 | P4 | Kịch bản dựng trong test: requires persisted mail | ném RuntimeError | L58→L59 (Đúng) | Pass |
| U096-WB-05 | P5 | Kịch bản dựng trong test: returns early when pre send marks sent without updating state | assert mail.state == QueuedMailStates.SENT; assert mail.saved_updates == [["state", "sent"]]; assert apply_calls == [] | L58→L61 (Sai); L61→L66 (Sai); L69→L70 (Đúng); L72→L77 (Đúng); L77→L78 (Đúng) | Pass |
