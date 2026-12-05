# U306 · `SubmitterAccessCodeForm.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/forms/access_code.py` (dòng 17–30)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U306_SubmitterAccessCodeForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U306-WB-01 | `START → 1 → 3 → 5 → EXIT` | L20→L22 (Sai); L27→L30 (Sai) |
| P2 | U306-WB-02 | `START → 1 → 2 → 3 → 4 → EXIT` | L20→L21 (Đúng); L27→L28 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U306-WB-01 | P1 | Kịch bản dựng trong test: submitter access code form init with instance preserves initial | assert form.initial["code"] == "KEEP"; assert "tracks" not in form.fields | L20→L22 (Sai); L27→L30 (Sai) | Pass |
| U306-WB-02 | P2 | has_active_tracks=True | assert form.event is event; assert form.initial["code"] == "GEN123"; assert ("tracks" in form.fields) is has_active_tracks; … (+1 assert) | L20→L21 (Đúng); L27→L28 (Đúng) | Pass |
