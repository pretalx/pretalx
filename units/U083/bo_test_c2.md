# U083 · `available_submission_types_for_submitter` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/submission.py` (dòng 685–724)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U083_available_submission_types_for_submitter.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = 19`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U083-WB-01 | `START → 1 → 3 → 5 → 7 → 8 → 7 → 9 → 11 → 12 → 11 → 13 → EXIT` | L696→L703 (Sai); L704→L707 (Sai); L707→L714 (Sai); L716→L717 (Đúng); L716→L719 (Sai); L722→L723 (Đúng); L722→L724 (Sai) |
| P2 | U083-WB-02 | `START → 1 → 3 → 4 → 3 → 5 → 6 → 11 → 13 → EXIT` | L696→L703 (Sai); L704→L705 (Đúng); L704→L707 (Sai); L707→L708 (Đúng); L722→L724 (Sai) |
| P3 | U083-WB-03 | `START → 1 → 2 → EXIT` | L696→L701 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U083-WB-01 | P1 | Kịch bản dựng trong test: deadlines and instance | assert ("exclude", {"deadline__lt": anchor}) in sub_types.calls; assert ("filter", {"pk__in": {3, 9}}) in sub_types.calls; assert ("filter", {"deadline__gte": anchor}) in sub_types_past.calls | L696→L703 (Sai); L704→L707 (Sai); L707→L714 (Sai); L716→L717 (Đúng); L716→L719 (Sai); L722→L723 (Đúng); L722→L724 (Sai) | Pass |
| U083-WB-02 | P2 | Kịch bản dựng trong test: access code branches | assert restricted is True; assert ("filter", {"pk__in": {10, 11}}) in sub_types.calls; assert restricted is False; … (+1 assert) | L696→L703 (Sai); L704→L705 (Đúng); L704→L707 (Sai); L707→L708 (Đúng); L722→L724 (Sai) | Pass |
| U083-WB-03 | P3 | Kịch bản dựng trong test: locked instance | assert restricted is False; assert sub_types.calls == [("filter", {"pk": 5})]; assert result is sub_types | L696→L701 (Đúng) | Pass |
