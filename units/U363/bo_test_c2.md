# U363 · `TrackTable.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/tables/cfp.py` (dòng 181–185)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U363_TrackTable___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U363-WB-01 | `START → 1 → 2 → EXIT` | L184→L185 (Đúng) |
| P2 | U363-WB-02 | `START → 1 → EXIT` | L184→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U363-WB-01 | P1 | attendee_signup=False | expected_excluded=['attendee_signup_required'] ¦ assert table.exclude == expected_excluded | L184→L185 (Đúng) | Pass |
| U363-WB-02 | P2 | attendee_signup=True | expected_excluded=[] ¦ assert table.exclude == expected_excluded | L184→thoát hàm (Sai) | Pass |
