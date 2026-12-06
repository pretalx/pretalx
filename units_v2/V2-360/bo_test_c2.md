# V2-360 · `create_user` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/domain/user.py` (dòng 30–46)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_360_create_user.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-360-WB-01 | `START → 1 → 2 → 4 → EXIT` | L40→L41 (Đúng) |
| P2 | V2-360-WB-02 | `START → 1 → 3 → 4 → EXIT` | L40→L43 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-360-WB-01 | P1 | `test_V2_360_c2_password_is_none` | res = create_user(email='u1@example.com', name=' Bob ', password=None) | assert res.kwargs['name'] == 'Bob'; assert res.events == ['unusable', 'clean', 'save'] | L40→L41 (Đúng) | Pass |
| V2-360-WB-02 | P2 | `test_V2_360_c2_password_provided` | res = create_user(email='u2@example.com', password='pw!') | assert res.kwargs['name'] == ''; assert res.events == [('pw', 'pw!'), 'clean', 'save'] | L40→L43 (Sai) | Pass |
