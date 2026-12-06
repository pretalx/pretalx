# V2-056 · `EventPluginSignal.send` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/signals.py` (dòng 60–89)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_056_EventPluginSignal_send.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 13`, `E = 16`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-056-WB-01 | `START → 1 → 3 → 4 → 6 → 7 → 6 → 8 → 9 → 8 → 11 → 9 → 8 → 9 → 10 → EXIT` | L69→L72 (Sai); L73→L79 (Sai); L79→L80 (Đúng); L79→L82 (Sai); L82→L83 (lặp); L82→L86 (thoát vòng lặp); L83→L82 (Sai); L83→L84 (Đúng) |
| P2 | V2-056-WB-02 | `START → 1 → 2 → EXIT` | L69→L70 (Đúng) |
| P3 | V2-056-WB-03 | `START → 1 → 3 → 4 → 5 → EXIT` | L69→L72 (Sai); L73→L77 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-056-WB-01 | P1 | `test_send_populates_app_cache_filters_active_and_sorts_responses` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_056_EventPluginSignal_send.py` | L69→L72 (Sai); L73→L79 (Sai); L79→L80 (Đúng); L79→L82 (Sai); L82→L83 (lặp); L82→L86 (thoát vòng lặp); L83→L82 (Sai); L83→L84 (Đúng) | Pass |
| V2-056-WB-02 | P2 | `test_send_raises_value_error_for_non_event_sender` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_056_EventPluginSignal_send.py` | L69→L70 (Đúng) | Pass |
| V2-056-WB-03 | P3 | `test_send_returns_empty_when_no_receivers_or_no_receivers_cached` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_056_EventPluginSignal_send.py` | L69→L72 (Sai); L73→L77 (Đúng) | Pass |
