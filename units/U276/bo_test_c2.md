# U276 · `error_view` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/errors.py` (dòng 106–123)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U276_error_view.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U276-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 3 → 5 → EXIT` | L109→L110 (Đúng); L109→L111 (Sai); L111→L112 (Đúng); L111→L113 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U276-WB-01 | P1 | Kịch bản dựng trong test: submission content form valid create with scheduling and speaker mail error | assert response.status_code == 302; assert response.url == "/orga/submissions/SUB1/"; assert wip_calls == [(form.instance, {"room": 1})]; … (+2 assert) | L109→L110 (Đúng); L109→L111 (Sai); L111→L112 (Đúng); L111→L113 (Sai) | Pass |
