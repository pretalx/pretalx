# U361 · `SubmitterAccessCodeTable.render_maximum_uses` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/tables/cfp.py` (dòng 77–78)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U361_SubmitterAccessCodeTable_render_maximum_uses.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U361-WB-01 | `START → 1 → EXIT` | record.maximum_uses = Sai |
| P2 | U361-WB-02 | `START → 1 → EXIT` | record.maximum_uses = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U361-WB-01 | P1 | maximum_uses=0 | expected='∞' ¦ assert table.render_maximum_uses(record) == expected | record.maximum_uses = Sai | Pass |
| U361-WB-02 | P2 | maximum_uses=5 | expected=5 ¦ assert table.render_maximum_uses(record) == expected | record.maximum_uses = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
