# U105 · `EventPluginSignal._is_active` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/signals.py` (dòng 40–58)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U105_EventPluginSignal__is_active.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 15`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U105-WB-01 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 7 → 9 → EXIT` | L45→L48 (Sai); L48→L50 (Sai); L50→L51 (Đúng); L54→L55 (Đúng); L54→L56 (Sai) |
| P2 | U105-WB-02 | `START → 1 → 3 → 4 → 3 → 5 → 10 → EXIT` | L45→L48 (Sai); L48→L49 (Đúng); L48→L50 (Sai); L50→L58 (Sai) |
| P3 | U105-WB-03 | `START → 1 → 2 → EXIT` | L45→L46 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U105-WB-01 | P1 | Kịch bản dựng trong test: resolves plugin from app cache by parent module | assert EventPluginSignal._is_active( SimpleNamespace(plugin_list=["my_plugin"]), receiver ) is True; assert EventPluginSignal._is_active( SimpleNamespace(plugin_list=["other_plugin"]), receiver ) is False | L45→L48 (Sai); L48→L50 (Sai); L50→L51 (Đúng); L54→L55 (Đúng); L54→L56 (Sai) | Pass |
| U105-WB-02 | P2 | Kịch bản dựng trong test: returns false when sender has no plugins or is none | assert EventPluginSignal._is_active(None, receiver) is False; assert ( EventPluginSignal._is_active(SimpleNamespace(plugin_list=[]), receiver) is False ) | L45→L48 (Sai); L48→L49 (Đúng); L48→L50 (Sai); L50→L58 (Sai) | Pass |
| U105-WB-03 | P3 | Kịch bản dựng trong test: returns true for core module | assert EventPluginSignal._is_active(None, receiver) is True | L45→L46 (Đúng) | Pass |
