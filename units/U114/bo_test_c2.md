# U114 · `generic_event_prefetch` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/domain/queries/log.py` (dòng 14–45)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U114_generic_event_prefetch.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U114-WB-01 | `START → 2 → 3 → 2 → 6 → 3 → 4 → 3 → 5 → EXIT` | L24→L25 (lặp); L24→L44 (thoát vòng lặp); L35→L36 (Đúng); L35→L37 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U114-WB-01 | P1 | Kịch bản dựng trong test: collects qualifying and supplementary paths | assert ct_calls == [(event_only_model, submission_and_user_model, question_model)]; assert result == ( "PREFETCH", "content_object", [ "QS(EventOnly:event__cfp)", "QS(SubmissionUser:submission__event__cfp,user)", "QS(QuestionItem:question__event__cfp)", ], ); assert prefetch_calls[0][0] == "content… | L24→L25 (lặp); L24→L44 (thoát vòng lặp); L35→L36 (Đúng); L35→L37 (Sai) | Pass |
