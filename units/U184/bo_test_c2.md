# U184 · `TableExportForm._get_ordering` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/exports.py` (dòng 163–170)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U184_TableExportForm__get_ordering.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U184-WB-01 | `START → 1 → 3 → 5 → EXIT` | L164→L166 (Sai); L166→L169 (Sai) |
| P2 | U184-WB-02 | `START → 1 → 2 → EXIT` | L164→L165 (Đúng) |
| P3 | U184-WB-03 | `START → 1 → 3 → 4 → EXIT` | L164→L166 (Sai); L166→L167 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U184-WB-01 | P1 | mode='initial' | expected=['-state'] ¦ assert form._get_ordering() == expected | L164→L166 (Sai); L166→L169 (Sai) | Pass |
| U184-WB-02 | P2 | mode='bound' | expected=['-title', 'state'] ¦ assert form._get_ordering() == expected | L164→L165 (Đúng) | Pass |
| U184-WB-03 | P3 | mode='instance' | expected=['state'] ¦ assert form._get_ordering() == expected | L164→L166 (Sai); L166→L167 (Đúng) | Pass |
