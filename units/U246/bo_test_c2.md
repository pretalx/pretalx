# U246 · `SubmissionValuesMixin.get_filter_options` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 178–183)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U246_SubmissionValuesMixin_get_filter_options.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U246-WB-01 | `START → 1 → 3 → EXIT` | L181→L183 (Sai) |
| P2 | U246-WB-02 | `START → 1 → 2 → EXIT` | L181→L182 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U246-WB-01 | P1 | user=None; only_reviewer=False | expected_limit=False ¦ assert options["base"] is True; assert "can_view_speakers" in options; assert options["limit_tracks"] == ["Track A"]; … (+1 assert) | L181→L183 (Sai) | Pass |
| U246-WB-02 | P2 | user=namespace(pk=2, has_perm=<function <lambda> at 0x00000229EAE0D8A0>, get_reviewe…; only_reviewer=True | expected_limit=True ¦ assert options["base"] is True; assert "can_view_speakers" in options; assert options["limit_tracks"] == ["Track A"]; … (+1 assert) | L181→L182 (Đúng) | Pass |
