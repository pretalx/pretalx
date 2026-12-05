# U313 · `SignupMixin.dispatch` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/views/talk.py` (dòng 319–326)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U313_SignupMixin_dispatch.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U313-WB-01 | `START → 1 → 2 → EXIT` | L320→L321 (Đúng) |
| P2 | U313-WB-02 | `START → 1 → 3 → EXIT` | L320→L326 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U313-WB-01 | P1 | Kịch bản dựng trong test: signup mixin dispatch redirects anonymous user | assert response.status_code == 302; assert response["Location"] == "/login/?next=/event/talk/ABC/#signup"; assert calls == [(event, "/event/talk/ABC/", "signup")] | L320→L321 (Đúng) | Pass |
| U313-WB-02 | P2 | Kịch bản dựng trong test: signup mixin dispatch delegates for authenticated user | assert result == "dispatched"; assert calls == [(request, ("pos",), {"slug": "ABC"})] | L320→L326 (Sai) | Pass |
