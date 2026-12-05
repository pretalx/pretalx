# U134 · `EventPluginSignal.send` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/signals.py` (dòng 60–89)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U134_EventPluginSignal_send.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 13`, `E = 16`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U134-WB-01 | `START → 2 → 4 → 6 → 7 → 6 → 8 → 9 → 8 → 11 → 9 → 8 → 9 → 10 → EXIT` | L69→L72 (Sai); L73→L79 (Sai); L79→L80 (Đúng); L79→L82 (Sai); L82→L83 (lặp); L82→L86 (thoát vòng lặp); L83→L82 (Sai); L83→L84 (Đúng) |
| P2 | U134-WB-02 | `START → 2 → 3 → EXIT` | L69→L70 (Đúng) |
| P3 | U134-WB-03 | `START → 2 → 4 → 5 → EXIT` | L69→L72 (Sai); L73→L77 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U134-WB-01 | P1 | Kịch bản dựng trong test: populates app cache filters active and sorts responses | assert populated == [True]; assert result == [(r_a, "a-res"), (r_b, "b-res")] | L69→L72 (Sai); L73→L79 (Sai); L79→L80 (Đúng); L79→L82 (Sai); L82→L83 (lặp); L82→L86 (thoát vòng lặp); L83→L82 (Sai); L83→L84 (Đúng) | Pass |
| U134-WB-02 | P2 | Kịch bản dựng trong test: raises value error for non event sender | ném ValueError | L69→L70 (Đúng) | Pass |
| U134-WB-03 | P3 | Kịch bản dựng trong test: returns empty when no receivers or no receivers cached | assert sig.send(sender=None) == []; assert sig.send(sender=event) == [] | L69→L72 (Sai); L73→L77 (Đúng) | Pass |
