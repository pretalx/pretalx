# U256 · `_build_datetime` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/forms/question.py` (dòng 193–210)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U256_build_datetime.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U256-WB-01 | `START → 1 → 3 → 5 → EXIT` | L195→L197 (Sai); L197→L199 (Sai) |
| P2 | U256-WB-02 | `START → 1 → 2 → 3 → 4 → EXIT` | L195→L196 (Đúng); L197→L198 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U256-WB-01 | P1 | min_dt=None; max_dt=None; initial=None | expected_validators=() ¦ assert tuple(type(v) for v in field.validators) == expected_validators; assert field.widget.attrs["min"] == min_dt.isoformat(); assert "min" not in field.widget.attrs; … (+4 assert) | L195→L197 (Sai); L197→L199 (Sai) | Pass |
| U256-WB-02 | P2 | min_dt=datetime.datetime(2026, 1, 1, 9, 0, tzinfo=datetime.timezone.utc); max_dt=datetime.datetime(2026, 1, 2, 18, 0, tzinfo=datetime.timezone.utc); initial='2026-01-01T12:00:00+00:00' | expected_validators=(<class 'pretalx.common.forms.validators.MinDateTimeValidator'>, <class 'pretal… ¦ assert tuple(type(v) for v in field.validators) == expected_validators; assert field.widget.attrs["min"] == min_dt.isoformat(); assert "min" not in field.widget.attrs; … (+4 assert) | L195→L196 (Đúng); L197→L198 (Đúng) | Pass |
