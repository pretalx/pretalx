# U327 · `get_thumbnail_field_name` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/image.py` (dòng 187–191)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U327_get_thumbnail_field_name.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U327-WB-01 | `START → 1 → 2 → 1 → 3 → EXIT` | L189→L190 (Đúng); L189→L191 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U327-WB-01 | P1 | Kịch bản dựng trong test: process image deletes unidentified image and thumbnails | assert deleted == ["avatar", "default"]; assert saved == [["avatar", "avatar_thumbnail"]] | L189→L190 (Đúng); L189→L191 (Sai) | Pass |
