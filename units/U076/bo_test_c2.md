# U076 · `update_check` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/update_check.py` (dòng 65–118)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U076_update_check.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 18`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U076-WB-01 | `START → 1 → 3 → 5 → 7 → 10 → 11 → EXIT` | L68→L71 (Sai); L71→L74 (Sai); L74→L79 (Sai); L107→L111 (Sai); L116→L117 (Đúng) |
| P2 | U076-WB-02 | `START → 1 → 3 → 4 → 5 → 6 → EXIT` | L68→L71 (Sai); L71→L72 (Đúng); L74→L75 (Đúng) |
| P3 | U076-WB-03 | `START → 1 → 3 → 5 → 7 → 10 → 12 → EXIT` | L68→L71 (Sai); L71→L74 (Sai); L74→L79 (Sai); L107→L111 (Sai); L116→L118 (Sai) |
| P4 | U076-WB-04 | `START → 1 → 3 → 5 → 7 → 9 → EXIT` | L68→L71 (Sai); L71→L74 (Sai); L74→L79 (Sai); L107→L108 (Đúng) |
| P5 | U076-WB-05 | `START → 1 → 2 → EXIT` | L68→L69 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U076-WB-01 | P1 | rdata={'version': {'updatable': True}, 'plugins': {}}; previous_result=None | expect_email=True; expect_warning=True ¦ assert bool(notified) is expect_email; assert holder.update_check_result_warning is expect_warning; assert holder.update_check_result == rdata | L68→L71 (Sai); L71→L74 (Sai); L74→L79 (Sai); L107→L111 (Sai); L116→L117 (Đúng) | Pass |
| U076-WB-02 | P2 | Kịch bản dựng trong test: sets id and stops in devserver | assert holder.update_check_id is not None; assert ("update_check_result", {"error": "development"}) in holder.set_calls | L68→L71 (Sai); L71→L72 (Đúng); L74→L75 (Đúng) | Pass |
| U076-WB-03 | P3 | rdata={'version': {'updatable': False}, 'plugins': {'p1': {'updatable': True}}}; previous_result={'version': {'updatable': False}, 'plugins': {'p1': {'updatable': True}}} | expect_email=False; expect_warning=True ¦ assert bool(notified) is expect_email; assert holder.update_check_result_warning is expect_warning; assert holder.update_check_result == rdata | L68→L71 (Sai); L71→L74 (Sai); L74→L79 (Sai); L107→L111 (Sai); L116→L118 (Sai) | Pass |
| U076-WB-04 | P4 | Kịch bản dựng trong test: handles non 200 response | assert ("update_check_result", {"error": "http_error"}) in holder.set_calls | L68→L71 (Sai); L71→L74 (Sai); L74→L79 (Sai); L107→L108 (Đúng) | Pass |
| U076-WB-05 | P5 | Kịch bản dựng trong test: returns early when disabled | assert holder.set_calls == [] | L68→L69 (Đúng) | Pass |
