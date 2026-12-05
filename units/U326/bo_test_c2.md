# U326 · `_save_image_as_webp` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/image.py` (dòng 76–103)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U326_save_image_as_webp.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U326-WB-01 | `START → 1 → 3 → EXIT` | L99→L102 (Sai) |
| P2 | U326-WB-02 | `START → 1 → 2 → EXIT` | L99→L100 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U326-WB-01 | P1 | current_name='newer.png' | expected_saved=False; expected_deleted=True ¦ assert result is expected_saved; assert saved_files == [("avatar.webp", False)]; assert instance.saved_fields == ["avatar"]; … (+3 assert) | L99→L102 (Sai) | Pass |
| U326-WB-02 | P2 | current_name='orig.png' | expected_saved=True; expected_deleted=False ¦ assert result is expected_saved; assert saved_files == [("avatar.webp", False)]; assert instance.saved_fields == ["avatar"]; … (+3 assert) | L99→L100 (Đúng) | Pass |
