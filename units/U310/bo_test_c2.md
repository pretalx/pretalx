# U310 · `validate_speakers_within_limit` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/validators/speaker.py` (dòng 11–35)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U310_validate_speakers_within_limit.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U310-WB-01 | `START → 1 → 3 → EXIT` | L27→L29 (Sai); L29→thoát hàm (Sai) |
| P2 | U310-WB-02 | `START → 1 → 2 → 3 → 4 → EXIT` | L27→L28 (Đúng); L29→L30 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U310-WB-01 | P1 | max_speakers=3; current=1; pending=1; additional=1 | Không ném ngoại lệ (test không có assert: chạy hết là đạt) | L27→L29 (Sai); L29→thoát hàm (Sai) | Pass |
| U310-WB-02 | P2 | max_speakers=None; current=50; pending=0; additional=1 | assert "maximum of" in str(exc_info.value); ném ValidationError | L27→L28 (Đúng); L29→L30 (Đúng) | Pass |
