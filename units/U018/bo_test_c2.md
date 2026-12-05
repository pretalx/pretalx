# U018 · `get_mail_context` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/context.py` (dòng 85–121)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U018_get_mail_context.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 22`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U018-WB-01 | `START → 1 → 2 → 3 → 5 → 6 → 5 → 12 → 7 → 5 → 7 → 8 → 7 → 8 → 9 → 10 → 9 → 11 → 12 → 13 → EXIT` | L102→L103 (Đúng); L104→L105 (Đúng); L109→L110 (lặp); L109→L119 (thoát vòng lặp); L113→L109 (thoát vòng lặp); L113→L114 (lặp); L114→L113 (Sai); L114→L115 (Đúng); L115→L116 (Đúng); L115→L118 (Sai); L119→L120 (Đúng) |
| P2 | U018-WB-02 | `START → 1 → 4 → 5 → 12 → 14 → EXIT` | L102→L106 (Sai); L109→L119 (thoát vòng lặp); L119→L121 (Sai) |
| P3 | U018-WB-03 | `START → 1 → 2 → 4 → 5 → 6 → 5 → 12 → 7 → 5 → 7 → 8 → 9 → 11 → 12 → 14 → EXIT` | L102→L103 (Đúng); L104→L106 (Sai); L109→L110 (lặp); L109→L119 (thoát vòng lặp); L113→L109 (thoát vòng lặp); L113→L114 (lặp); L114→L115 (Đúng); L115→L118 (Sai); L119→L121 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U018-WB-01 | P1 | Kịch bản dựng trong test: resolves placeholders slot and extra context | assert ctx.context_args == { "event": event, "submission": submission, "slot": slot, "user": user, }; assert ctx.placeholders == {"event_name": p_single, "slot_room": p_slot}; assert ctx.context["account_link"] == ""; … (+2 assert) | L102→L103 (Đúng); L104→L105 (Đúng); L109→L110 (lặp); L109→L119 (thoát vòng lặp); L113→L109 (thoát vòng lặp); L113→L114 (lặp); L114→L113 (Sai); L114→L115 (Đúng); L115→L116 (Đúng); L115→L118 (Sai); L119→L120 (Đúng) | Pass |
| U018-WB-02 | P2 | Kịch bản dựng trong test: preserves explicit slot and handles empty kwargs | assert ctx.context_args["slot"] is explicit_slot; assert ctx.placeholders == {}; assert ctx.context == {} | L102→L106 (Sai); L109→L119 (thoát vòng lặp); L119→L121 (Sai) | Pass |
| U018-WB-03 | P3 | slot=None | expected_has_slot=False ¦ assert ("slot" in ctx.context_args) is expected_has_slot; assert "account_link" in ctx.placeholders; assert "account_link" not in ctx.context | L102→L103 (Đúng); L104→L106 (Sai); L109→L110 (lặp); L109→L119 (thoát vòng lặp); L113→L109 (thoát vòng lặp); L113→L114 (lặp); L114→L115 (Đúng); L115→L118 (Sai); L119→L121 (Sai) | Pass |
