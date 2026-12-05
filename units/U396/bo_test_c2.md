# U396 · `CfP.tag_limits` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/models/cfp.py` (dòng 208–210)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U396_CfP_tag_limits.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U396-WB-01 | `START → 1 → EXIT` | self.fields.get("tags") = Sai |
| P2 | U396-WB-02 | `START → 1 → EXIT` | self.fields.get("tags") = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U396-WB-01 | P1 | Kịch bản dựng trong test: falls back to default fields | assert cfp.tag_limits == (expected.get("min"), expected.get("max")) | self.fields.get("tags") = Sai | Pass |
| U396-WB-02 | P2 | Kịch bản dựng trong test: uses configured tags field | assert cfp.tag_limits == (1, 4) | self.fields.get("tags") = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
