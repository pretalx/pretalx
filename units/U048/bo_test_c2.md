# U048 · `build_changelog` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/domain/changelog.py` (dòng 11–62)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U048_build_changelog.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 17`, `E = 22`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U048-WB-01 | `START → 1 → 3 → 5 → 6 → 5 → 7 → 8 → 9 → 8 → 10 → 11 → 12 → 11 → 13 → 14 → 13 → 15 → EXIT` | L16→L18 (Sai); L18→L21 (Sai); L21→L22 (lặp); L21→L26 (thoát vòng lặp); L49→L50 (lặp); L49→L51 (thoát vòng lặp); L54→L55 (lặp); L54→L59 (thoát vòng lặp); L59→L60 (lặp); L59→L62 (thoát vòng lặp) |
| P2 | U048-WB-02 | `START → 1 → 3 → 4 → 5 → 6 → 5 → 7 → 8 → 10 → 11 → 13 → 14 → 13 → 15 → EXIT` | L16→L18 (Sai); L18→L19 (Đúng); L21→L22 (lặp); L21→L26 (thoát vòng lặp); L49→L51 (thoát vòng lặp); L54→L59 (thoát vòng lặp); L59→L60 (lặp); L59→L62 (thoát vòng lặp) |
| P3 | U048-WB-03 | `START → 1 → 2 → EXIT` | L16→L17 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U048-WB-01 | P1 | Kịch bản dựng trong test: hydrates schedules without limit | assert result == [s1, s2]; assert s1.previous_schedule is s2; assert s2.previous_schedule is None; … (+6 assert) | L16→L18 (Sai); L18→L21 (Sai); L21→L22 (lặp); L21→L26 (thoát vòng lặp); L49→L50 (lặp); L49→L51 (thoát vòng lặp); L54→L55 (lặp); L54→L59 (thoát vòng lặp); L59→L60 (lặp); L59→L62 (thoát vòng lặp) | Pass |
| U048-WB-02 | P2 | Kịch bản dựng trong test: applies limit while keeping previous schedule | assert result == [s1]; assert s1.previous_schedule is s2; assert s1.scheduled_talks == [] | L16→L18 (Sai); L18→L19 (Đúng); L21→L22 (lặp); L21→L26 (thoát vòng lặp); L49→L51 (thoát vòng lặp); L54→L59 (thoát vòng lặp); L59→L60 (lặp); L59→L62 (thoát vòng lặp) | Pass |
| U048-WB-03 | P3 | Kịch bản dựng trong test: returns empty when no schedules | assert changelog.build_changelog(event) == [] | L16→L17 (Đúng) | Pass |
