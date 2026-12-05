# U384 · `validate_username` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/models/user.py` (dòng 63–69)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U384_validate_username.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U384-WB-01 | `START → 2 → EXIT` | L68→thoát hàm (Sai) |
| P2 | U384-WB-02 | `START → 2 → 3 → EXIT` | L68→L69 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U384-WB-01 | P1 | username='Alice <Bob>' | Không ném ngoại lệ (test không có assert: chạy hết là đạt) | L68→thoát hàm (Sai) | Pass |
| U384-WB-02 | P2 | Kịch bản dựng trong test: rejects html or markdown | ném ValidationError | L68→L69 (Đúng) | Pass |
