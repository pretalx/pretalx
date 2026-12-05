# U222 · `validate_resource_link_xor_file` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/validators/resource.py` (dòng 8–14)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U222_validate_resource_link_xor_file.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U222-WB-01 | `START → 1 → 3 → 4 → EXIT` | L9→L13 (Sai); L13→L14 (Đúng) |
| P2 | U222-WB-02 | `START → 1 → 2 → EXIT` | L9→L10 (Đúng) |
| P3 | U222-WB-03 | `START → 1 → 3 → EXIT` | L9→L13 (Sai); L13→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U222-WB-01 | P1 | link=''; resource=None | expected_fragment='provide a link or upload a file' ¦ assert expected_fragment in str(exc_info.value); ném ValidationError | L9→L13 (Sai); L13→L14 (Đúng) | Pass |
| U222-WB-02 | P2 | link='https://example.com/slides.pdf'; resource='slides.pdf' | expected_fragment='cannot do both' ¦ assert expected_fragment in str(exc_info.value); ném ValidationError | L9→L10 (Đúng) | Pass |
| U222-WB-03 | P3 | link=None; resource='slides.pdf' | Không ném ngoại lệ (test không có assert: chạy hết là đạt) | L9→L13 (Sai); L13→thoát hàm (Sai) | Pass |
