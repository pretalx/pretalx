# U223 · `validate_unique_track_name` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/validators/track.py` (dòng 8–19)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U223_validate_unique_track_name.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U223-WB-01 | `START → 1 → 3 → EXIT` | L14→L16 (Sai); L18→thoát hàm (Sai) |
| P2 | U223-WB-02 | `START → 1 → 3 → 4 → EXIT` | L14→L16 (Sai); L18→L19 (Đúng) |
| P3 | U223-WB-03 | `START → 1 → 2 → EXIT` | L14→L15 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U223-WB-01 | P1 | Kịch bản dựng trong test: allows distinct sibling names | assert siblings.excluded_pk == 5 | L14→L16 (Sai); L18→thoát hàm (Sai) | Pass |
| U223-WB-02 | P2 | Kịch bản dựng trong test: rejects duplicate name | assert "name" in exc_info.value.message_dict; ném ValidationError | L14→L16 (Sai); L18→L19 (Đúng) | Pass |
| U223-WB-03 | P3 | Kịch bản dựng trong test: skips without event or name | Không ném ngoại lệ (test không có assert: chạy hết là đạt) | L14→L15 (Đúng) | Pass |
