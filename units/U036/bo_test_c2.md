# U036 · `ReviewTable._load_all_scores` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 770–817)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U036_ReviewTable__load_all_scores.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 23`, `V(G) = 9`, `C2 = 16/16 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U036-WB-01 | `START → 1 → 3 → 4 → 5 → 6 → 5 → 9 → 6 → 5 → 6 → 7 → 6 → 7 → 8 → 10 → 11 → 10 → EXIT` | L779→L783 (Sai); L791→L792 (Đúng); L793→L794 (lặp); L793→L800 (thoát vòng lặp); L794→L793 (thoát vòng lặp); L794→L795 (lặp); L795→L794 (Sai); L795→L796 (Đúng); L805→L806 (lặp); L805→thoát hàm (thoát vòng lặp) |
| P2 | U036-WB-02 | `START → 1 → 3 → 12 → 13 → 12 → EXIT → 13 → 12 → 13 → 14 → EXIT` | L779→L783 (Sai); L791→L811 (Sai); L811→L812 (lặp); L811→thoát hàm (thoát vòng lặp); L812→L811 (Sai); L812→L813 (Đúng) |
| P3 | U036-WB-03 | `START → 1 → 2 → EXIT` | L779→L780 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U036-WB-01 | P1 | aggregate_method='mean' | expected_score=3.0 ¦ assert table._scores_cache == {1: {10: expected_score}} | L779→L783 (Sai); L791→L792 (Đúng); L793→L794 (lặp); L793→L800 (thoát vòng lặp); L794→L793 (thoát vòng lặp); L794→L795 (lặp); L795→L794 (Sai); L795→L796 (Đúng); L805→L806 (lặp); L805→thoát hàm (thoát vòng lặp) | Pass |
| U036-WB-02 | P2 | Kịch bản dựng trong test: review table load all scores only own reviews | assert table._scores_cache == {1: {10: 4}} | L779→L783 (Sai); L791→L811 (Sai); L811→L812 (lặp); L811→thoát hàm (thoát vòng lặp); L812→L811 (Sai); L812→L813 (Đúng) | Pass |
| U036-WB-03 | P3 | Kịch bản dựng trong test: review table load all scores empty rows | assert table._scores_cache == {} | L779→L780 (Đúng) | Pass |
