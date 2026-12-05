# V2-106 · `get_all_plugins` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/plugins.py` (dòng 23–43)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_106_get_all_plugins.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-106-BVA-01 | Biên | `len(app_configs) = 0` | `apps.get_app_configs()` trả về `[]` | `get_all_plugins()` | Vòng lặp 0 lần; trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-106-BVA-02 | Cận biên | `len(app_configs) = 1` | 1 plugin `"pretalx Alpha"` | `get_all_plugins()` | Vòng lặp 1 lần; trả về `[Alpha]` | Đúng như kết quả mong đợi | Pass |
| V2-106-BVA-03 | Cận biên | `len(app_configs) = 2` | 2 plugin `"Beta"` và `"pretalx Alpha"` (cùng không highlighted) | `get_all_plugins()` | Vòng lặp 2 lần; sắp xếp trả về `[pretalx Alpha, Beta]` | Đúng như kết quả mong đợi | Pass |
