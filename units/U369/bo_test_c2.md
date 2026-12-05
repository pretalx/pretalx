# U369 · `CfPTextDetail.form_valid` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 158–179)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U369_CfPTextDetail_form_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U369-WB-01 | `START → 1 → EXIT` | self.sform.is_valid() = Đúng |
| P2 | U369-WB-02 | `START → 1 → EXIT` | self.sform.is_valid() = Sai |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U369-WB-01 | P1 | Kịch bản dựng trong test: cfp text detail form valid | assert result == "super-result"; assert recorded["sform_save"] == [True]; assert recorded["super"] == ["main-form"]; … (+2 assert) | self.sform.is_valid() = Đúng | Pass |
| U369-WB-02 | P2 | Kịch bản dựng trong test: cfp text detail form valid invalid sform | assert result == "invalid-response"; assert recorded["invalid"] == ["main-form"]; assert len(recorded["error"]) == 1 | self.sform.is_valid() = Sai | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
