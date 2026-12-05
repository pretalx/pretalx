# U218 · `SubmissionContent._formset` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 576–596)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U218_SubmissionContent__formset.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U218-WB-01 | `START → 1 → 2 → EXIT` | L577→L578 (Đúng) |
| P2 | U218-WB-02 | `START → 1 → 3 → EXIT` | L577→L579 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U218-WB-01 | P1 | Kịch bản dựng trong test: submission content formset disabled | assert view._formset is None | L577→L578 (Đúng) | Pass |
| U218-WB-02 | P2 | method='GET'; has_submission=False | assert isinstance(formset, _DummyFormsetClass); assert captured["prefix"] == "resource"; assert captured["queryset"] == ("existing-qs" if has_submission else "none-qs"); … (+4 assert) | L577→L579 (Sai) | Pass |
