# U288 · `VerifyView.get_success_url` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/auth.py` (dòng 83–87)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U288_VerifyView_get_success_url.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U288-WB-01 | `START → 1 → 3 → EXIT` | L85→L87 (Sai) |
| P2 | U288-WB-02 | `START → 1 → 2 → EXIT` | L85→L86 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U288-WB-01 | P1 | Kịch bản dựng trong test: verify view get success url builds login redirect for other user | assert result == f"/login/?next={reverse('orga:event.list')}"; assert captured["args"] == (None, reverse("orga:event.list")) | L85→L87 (Sai) | Pass |
| U288-WB-02 | P2 | Kịch bản dựng trong test: verify view get success url falls back to event list for same user | assert result == reverse("orga:event.list") | L85→L86 (Đúng) | Pass |
