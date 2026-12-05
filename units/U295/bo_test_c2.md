# U295 · `SpeakerCreate.form_valid` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/speaker.py` (dòng 81–91)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U295_SpeakerCreate_form_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U295-WB-01 | `START → 1 → 3 → EXIT` | L82→L84 (Sai) |
| P2 | U295-WB-02 | `START → 1 → 2 → EXIT` | L82→L83 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U295-WB-01 | P1 | Kịch bản dựng trong test: speaker create form valid creates speaker and redirects | assert created_with == [view.request.user]; assert len(success_calls) == 1; assert response.status_code == 302; … (+1 assert) | L82→L84 (Sai) | Pass |
| U295-WB-02 | P2 | Kịch bản dựng trong test: speaker create form valid without speaker data | assert response.status_code == 302; assert response.url == "/orga/speakers/" | L82→L83 (Đúng) | Pass |
