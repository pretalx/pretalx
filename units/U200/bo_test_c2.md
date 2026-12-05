# U200 · `validate_option_count` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/validators/question.py` (dòng 31–38)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U200_validate_option_count.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U200-WB-01 | `START → 1 → 2 → EXIT` | L33→L34 (Đúng) |
| P2 | U200-WB-02 | `START → 1 → EXIT` | L33→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U200-WB-01 | P1 | value=None; min_number=1; max_number=None | expected_count='You selected 0 options.' ¦ assert expected_count in str(exc_info.value); ném ValidationError | L33→L34 (Đúng) | Pass |
| U200-WB-02 | P2 | value=None; min_number=0; max_number=0 | Không ném ngoại lệ (test không có assert: chạy hết là đạt) | L33→thoát hàm (Sai) | Pass |
