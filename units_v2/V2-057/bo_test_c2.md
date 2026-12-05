# V2-057 · `EventPluginSignal.send_robust` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/signals.py` (dòng 91–125)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_057_EventPluginSignal_send_robust.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 13`, `E = [{'from': 'B10', 'to': 'B8', 'label': ''}, {'from': 'B11', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'B3', 'label': 'Đúng'}, {'from': 'B2', 'to': 'B4', 'label': 'Sai'}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'B4', 'to': 'B5', 'label': 'Đúng'}, {'from': 'B4', 'to': 'B6', 'label': 'Sai'}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'B6', 'to': 'B7', 'label': 'Đúng'}, {'from': 'B6', 'to': 'B8', 'label': 'Sai'}, {'from': 'B7', 'to': 'B8', 'label': ''}, {'from': 'B8', 'to': 'B11', 'label': 'thoát vòng lặp'}, {'from': 'B8', 'to': 'B9', 'label': 'lặp'}, {'from': 'B9', 'to': 'B10', 'label': 'Đúng'}, {'from': 'B9', 'to': 'B8', 'label': 'Sai'}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-057-WB-01 | `START → 1 → 3 → 4 → 6 → 8 → 9 → 8 → 11 → 9 → 8 → 9 → 10 → EXIT` | L101→L104 (Sai); L105→L111 (Sai); L111→L114 (Sai); L114→L115 (lặp); L114→L122 (thoát vòng lặp); L115→L114 (Sai); L115→L116 (Đúng) |
| P2 | V2-057-WB-02 | `START → 1 → 3 → 4 → 6 → 7 → 8 → 11 → EXIT` | L101→L104 (Sai); L105→L111 (Sai); L111→L112 (Đúng); L114→L122 (thoát vòng lặp) |
| P3 | V2-057-WB-03 | `START → 1 → 2 → EXIT` | L101→L102 (Đúng) |
| P4 | V2-057-WB-04 | `START → 1 → 3 → 4 → 5 → EXIT` | L101→L104 (Sai); L105→L109 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-057-WB-01 | P1 | `test_c2_populated_cache_and_active_inactive_error_receivers` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_057_EventPluginSignal_send_robust.py` | L101→L104 (Sai); L105→L111 (Sai); L111→L114 (Sai); L114→L115 (lặp); L114→L122 (thoát vòng lặp); L115→L114 (Sai); L115→L116 (Đúng) | Pass |
| V2-057-WB-02 | P2 | `test_c2_empty_cache_and_zero_live_receivers` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_057_EventPluginSignal_send_robust.py` | L101→L104 (Sai); L105→L111 (Sai); L111→L112 (Đúng); L114→L122 (thoát vòng lặp) | Pass |
| V2-057-WB-03 | P3 | `test_c2_invalid_sender_raises` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_057_EventPluginSignal_send_robust.py` | L101→L102 (Đúng) | Pass |
| V2-057-WB-04 | P4 | `test_c2_no_receivers_early_return` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_057_EventPluginSignal_send_robust.py` | L101→L104 (Sai); L105→L109 (Đúng) | Pass |
