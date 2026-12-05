# U227 · `InfoStep.get_form_initial` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/flow/steps.py` (dòng 65–75)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U227_InfoStep_get_form_initial.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 10`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U227-WB-01 | `START → 2 → 3 → 2 → 6 → 3 → 2 → 3 → 4 → 2 → EXIT` | L67→L68 (lặp); L67→L75 (thoát vòng lặp); L69→L67 (Sai); L69→L70 (Đúng); L73→L67 (Sai) |
| P2 | U227-WB-02 | `START → 2 → 3 → 2 → 6 → 3 → 4 → 5 → EXIT` | L67→L68 (lặp); L67→L75 (thoát vòng lặp); L69→L70 (Đúng); L73→L74 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U227-WB-01 | P1 | Kịch bản dựng trong test: info step get form initial skips missing objects | assert initial == {}; assert track_qs.filter_kwargs == {"event": event, "pk": 99} | L67→L68 (lặp); L67→L75 (thoát vòng lặp); L69→L67 (Sai); L69→L70 (Đúng); L73→L67 (Sai) | Pass |
| U227-WB-02 | P2 | Kịch bản dựng trong test: info step get form initial resolves valid and ignores invalid params | assert initial == {"title": "Preset", "submission_type": expected_type} | L67→L68 (lặp); L67→L75 (thoát vòng lặp); L69→L70 (Đúng); L73→L74 (Đúng) | Pass |
