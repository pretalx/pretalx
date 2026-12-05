# U287 · `TestMailView.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/admin.py` (dòng 69–106)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U287_TestMailView_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 7`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U287-WB-01 | `START → 1 → 3 → EXIT` | L70→L80 (Sai) |
| P2 | U287-WB-02 | `START → 1 → 2 → EXIT` | L70→L71 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U287-WB-01 | P1 | exc=OSError('network down') | assert response.status_code == 302; assert response.url == reverse("orga:admin.dashboard"); assert recorded["success"] == []; … (+2 assert) | L70→L80 (Sai) | Pass |
| U287-WB-02 | P2 | Kịch bản dựng trong test: test mail view post without admins shows error | assert response.status_code == 302; assert response.url == reverse("orga:admin.dashboard"); assert len(recorded["error"]) == 1; … (+2 assert) | L70→L71 (Đúng) | Pass |
