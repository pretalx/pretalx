# V2-188 · `UserApiToken.get_endpoint_permissions_display` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/models/auth_token.py` (dòng 170–181)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_188_UserApiToken_get_endpoint_permissions_display.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-188-WB-01 | `START → 1 → 2 → 5 → EXIT` | L172→L181 (thoát vòng lặp) |
| P2 | V2-188-WB-02 | `START → 1 → 2 → 3 → 2 → 5 → EXIT ; START → 1 → 2 → 3 → 4 → 2 → 5 → EXIT` | L172→L173 (lặp); L172→L181 (thoát vòng lặp); L174→L172 (Sai); L174→L175 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-188-WB-01 | P1 | `test_V2_188_C2_01_empty_endpoints_constant_zero_iterations` | token = SimpleNamespace(endpoints={'events': ['list']}) | assert UserApiToken.get_endpoint_permissions_display(token) == [] | L172→L181 (thoát vòng lặp) | Pass |
| V2-188-WB-02 | P2 | `test_V2_188_C2_02_mixed_empty_and_nonempty_permissions` | token = SimpleNamespace(endpoints={'events': ['list', 'actions']}) | assert UserApiToken.get_endpoint_permissions_display(token) == [('/events', [LABELS['list'], LABELS['actions'… | L172→L173 (lặp); L172→L181 (thoát vòng lặp); L174→L172 (Sai); L174→L175 (Đúng) | Pass |
