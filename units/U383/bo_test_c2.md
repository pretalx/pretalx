# U383 · `ProfilePictureMixin.avatar_url` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/models/picture.py` (dòng 42–50)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U383_ProfilePictureMixin_avatar_url.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U383-WB-01 | `START → 1 → EXIT` | L49→thoát hàm (Sai) |
| P2 | U383-WB-02 | `START → 1 → 2 → EXIT` | L49→L50 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U383-WB-01 | P1 | Kịch bản dựng trong test: returns none without profile picture | assert subject.avatar_url is None | L49→thoát hàm (Sai) | Pass |
| U383-WB-02 | P2 | Kịch bản dựng trong test: returns picture url when present | assert subject.avatar_url == "/media/avatars/7.png" | L49→L50 (Đúng) | Pass |
