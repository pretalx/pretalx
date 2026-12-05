# U203 · `RequestRequire.validate_field_length` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/forms.py` (dòng 184–195)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U203_RequestRequire_validate_field_length.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U203-WB-01 | `START → 1 → EXIT` | L186→thoát hàm (Sai) |
| P2 | U203-WB-02 | `START → 1 → 2 → EXIT` | L186→L187 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U203-WB-01 | P1 | value='hello'; min_length=3; max_length=10; count_in='chars' | Không ném ngoại lệ (test không có assert: chạy hết là đạt) | L186→thoát hàm (Sai) | Pass |
| U203-WB-02 | P2 | value='hi'; min_length=5; max_length=10; count_in='chars' | expected_fragment='You wrote 2 characters.' ¦ assert expected_fragment in str(exc_info.value); ném forms.ValidationError | L186→L187 (Đúng) | Pass |
