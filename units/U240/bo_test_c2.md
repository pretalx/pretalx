# U240 · `build_session_mail_task_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/compose.py` (dòng 37–51)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U240_build_session_mail_task_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 12`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U240-WB-01 | `START → 2 → 3 → 2 → 8 → 3 → 4 → 3 → 5 → 6 → 5 → 7 → EXIT` | L39→L40 (lặp); L39→L47 (thoát vòng lặp); L41→L42 (Đúng); L41→L43 (Sai); L43→L44 (Đúng); L43→L45 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U240-WB-01 | P1 | Kịch bản dựng trong test: includes optional submission and slot | assert result == { "template_id": 12, "recipients": [ {"speaker_id": 1}, {"speaker_id": 2, "submission_id": 20, "slot_id": 200}, {"speaker_id": 3}, ], "skip_queue": True, } | L39→L40 (lặp); L39→L47 (thoát vòng lặp); L41→L42 (Đúng); L41→L43 (Sai); L43→L44 (Đúng); L43→L45 (Sai) | Pass |
