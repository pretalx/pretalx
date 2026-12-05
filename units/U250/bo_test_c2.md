# U250 · `Anonymise.form_valid` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 888–897)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U250_Anonymise_form_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U250-WB-01 | `START → 1 → 3 → 4 → 6 → EXIT` | L889→L892 (Sai); L895→L897 (Sai) |
| P2 | U250-WB-02 | `START → 1 → 2 → 4 → 5 → EXIT` | L889→L890 (Đúng); L895→L896 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U250-WB-01 | P1 | Kịch bản dựng trong test: marks anonymised and redirects to self | assert saved == [True]; assert "marked as anonymised" in success_msgs[0].lower(); assert response.status_code == 302; … (+1 assert) | L889→L892 (Sai); L895→L897 (Sai) | Pass |
| U250-WB-02 | P2 | Kịch bản dựng trong test: updates and redirects to next | assert saved == [True]; assert "updated" in success_msgs[0].lower(); assert response.status_code == 302; … (+1 assert) | L889→L890 (Đúng); L895→L896 (Đúng) | Pass |
