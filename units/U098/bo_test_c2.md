# U098 · `QuestionView.base_search_url` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 362–381)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U098_QuestionView_base_search_url.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = 20`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U098-WB-01 | `START → 1 → 3 → 4 → 6 → 7 → 8 → 10 → 13 → EXIT` | L363→L365 (Sai); L368→L369 (Đúng); L371→L373 (không khớp); L373→L374 (khớp); L375→L377 (Sai); L377→L381 (Sai) |
| P2 | U098-WB-02 | `START → 1 → 3 → 4 → 5 → 8 → 9 → 10 → 11 → EXIT` | L363→L365 (Sai); L368→L369 (Đúng); L371→L372 (khớp); L375→L376 (Đúng); L377→L378 (Đúng) |
| P3 | U098-WB-03 | `START → 1 → 2 → EXIT` | L363→L364 (Đúng) |
| P4 | U098-WB-04 | `START → 1 → 3 → 4 → 6 → 8 → 10 → 13 → EXIT` | L363→L365 (Sai); L368→L369 (Đúng); L371→L373 (không khớp); L373→L375 (không khớp); L375→L377 (Sai); L377→L381 (Sai) |
| P5 | U098-WB-05 | `START → 1 → 3 → 12 → EXIT` | L363→L365 (Sai); L368→L380 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U098-WB-01 | P1 | obj=namespace(id=5, target='submission'); query={'role': 'confirmed'} | expected='/orga/subs/?state=confirmed&question_5=' ¦ assert view.base_search_url == expected | L363→L365 (Sai); L368→L369 (Đúng); L371→L373 (không khớp); L373→L374 (khớp); L375→L377 (Sai); L377→L381 (Sai) | Pass |
| U098-WB-02 | P2 | obj=namespace(id=5, target='submission'); query={'role': 'accepted', 'track': '2', 'submission_type': '3'} | expected='/orga/subs/?state=accepted&state=confirmed&track=2&submission_type=3&question_… ¦ assert view.base_search_url == expected | L363→L365 (Sai); L368→L369 (Đúng); L371→L372 (khớp); L375→L376 (Đúng); L377→L378 (Đúng) | Pass |
| U098-WB-03 | P3 | obj=None; query={} | expected=None ¦ assert view.base_search_url == expected | L363→L364 (Đúng) | Pass |
| U098-WB-04 | P4 | obj=namespace(id=5, target='submission'); query={} | expected='/orga/subs/?question_5=' ¦ assert view.base_search_url == expected | L363→L365 (Sai); L368→L369 (Đúng); L371→L373 (không khớp); L373→L375 (không khớp); L375→L377 (Sai); L377→L381 (Sai) | Pass |
| U098-WB-05 | P5 | obj=namespace(id=7, target='speaker'); query={} | expected='/orga/speakers/?question_7=' ¦ assert view.base_search_url == expected | L363→L365 (Sai); L368→L380 (Sai) | Pass |
