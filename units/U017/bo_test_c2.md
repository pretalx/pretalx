# U017 · `render_diff` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/text/diff.py` (dòng 88–155)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U017_render_diff.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 17`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U017-WB-01 | `START → 1 → 2 → 1 → 5 → 2 → 4 → 6 → 7 → 6 → 12 → 7 → 8 → 7 → 9 → 10 → EXIT` | L111→L112 (Đúng); L111→L122 (Sai); L113→L115 (Sai); L131→L132 (lặp); L131→L145 (thoát vòng lặp); L134→L135 (khớp); L134→L137 (không khớp); L137→L138 (khớp) |
| P2 | U017-WB-02 | `START → 1 → 5 → 6 → 7 → 6 → 12 → 7 → 8 → 7 → 9 → 10 → 9 → 11 → EXIT` | L111→L122 (Sai); L131→L132 (lặp); L131→L145 (thoát vòng lặp); L134→L135 (khớp); L134→L137 (không khớp); L137→L138 (khớp); L137→L140 (không khớp) |
| P3 | U017-WB-03 | `START → 1 → 2 → 3 → EXIT` | L111→L112 (Đúng); L113→L114 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U017-WB-01 | P1 | Kịch bản dựng trong test: change row localized dict diffs | assert len(res_single["rows"]) == 1; assert res_single["rows"][0]["language"] == "en"; assert res_single["rows"][0]["old"] == "Hello"; … (+5 assert) | L111→L112 (Đúng); L111→L122 (Sai); L113→L115 (Sai); L131→L132 (lặp); L131→L145 (thoát vòng lặp); L134→L135 (khớp); L134→L137 (không khớp); L137→L138 (khớp) | Pass |
| U017-WB-02 | P2 | Kịch bản dựng trong test: markdown diff invokes render markdown | assert result["is_diff"] is True; assert result["old_html"].startswith("<rendered>"); assert "<del>old</del>" in result["old_html"]; … (+2 assert) | L111→L122 (Sai); L131→L132 (lặp); L131→L145 (thoát vòng lặp); L134→L135 (khớp); L134→L137 (không khớp); L137→L138 (khớp); L137→L140 (không khớp) | Pass |
| U017-WB-03 | P3 | Kịch bản dựng trong test: non diff without markdown | assert result == {"is_diff": False} | L111→L112 (Đúng); L113→L114 (Đúng) | Pass |
