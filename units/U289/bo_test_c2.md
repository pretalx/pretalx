# U289 · `QuestionView.get_generic_title` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 279–287)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U289_QuestionView_get_generic_title.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U289-WB-01 | `START → 1 → 3 → 4 → EXIT` | L280→L285 (Sai); L285→L286 (Đúng) |
| P2 | U289-WB-02 | `START → 1 → 3 → 5 → EXIT` | L280→L285 (Sai); L285→L287 (Sai) |
| P3 | U289-WB-03 | `START → 1 → 2 → EXIT` | L280→L281 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U289-WB-01 | P1 | instance=None; action='create' | expected_substr='New custom field' ¦ assert expected_substr in title | L280→L285 (Sai); L285→L286 (Đúng) | Pass |
| U289-WB-02 | P2 | instance=None; action='list' | expected_substr='Custom fields' ¦ assert expected_substr in title | L280→L285 (Sai); L285→L287 (Sai) | Pass |
| U289-WB-03 | P3 | instance=namespace(question='T-Shirt'); action='detail' | expected_substr='T-Shirt' ¦ assert expected_substr in title | L280→L281 (Đúng) | Pass |
