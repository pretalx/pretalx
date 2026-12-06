# V2-250 · `get_language_from_user` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/middleware/locale.py` (dòng 41–43)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_250_get_language_from_user.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-250-WB-01 | `START → 1 → 2 → EXIT` | L42→L43 (Đúng) |
| P2 | V2-250-WB-02 | `START → 1 → EXIT` | L42→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-250-WB-01 | P1 | `test_v2_250_c2_branch_true_authenticated` | calls = []; request = SimpleNamespace(user=SimpleNamespace(is_authenticated=True, locale='de')) | assert locale_mod.get_language_from_user(request, ['en', 'de']) == 'de'; assert calls == [('de', ['en', 'de'])] | L42→L43 (Đúng) | Pass |
| V2-250-WB-02 | P2 | `test_v2_250_c2_branch_false_unauthenticated` | calls = []; request = SimpleNamespace(user=SimpleNamespace(is_authenticated=False, locale='en')) | assert locale_mod.get_language_from_user(request, ['en', 'de']) is None; assert calls == [] | L42→thoát hàm (Sai) | Pass |
