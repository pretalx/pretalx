# V2-028 · `UploadView.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/views/upload.py` (dòng 56–88)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_028_UploadView_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 21`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-028-WB-01 | `START → 1 → 3 → 4 → 6 → 8 → 9 → 11 → 13 → 15 → EXIT` | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L68 (Sai); L68→L73 (Sai); L73→L79 (Sai) |
| P2 | V2-028-WB-02 | `START → 1 → 2 → EXIT` | L57→L58 (Đúng) |
| P3 | V2-028-WB-03 | `START → 1 → 3 → 4 → 5 → EXIT` | L57→L59 (Sai); L60→L61 (Đúng) |
| P4 | V2-028-WB-04 | `START → 1 → 3 → 4 → 6 → 7 → EXIT` | L57→L59 (Sai); L60→L62 (Sai); L62→L63 (Đúng) |
| P5 | V2-028-WB-05 | `START → 1 → 3 → 4 → 6 → 8 → 9 → 10 → EXIT` | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L67 (Đúng) |
| P6 | V2-028-WB-06 | `START → 1 → 3 → 4 → 6 → 8 → 9 → 11 → 12 → EXIT` | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L68 (Sai); L68→L69 (Đúng) |
| P7 | V2-028-WB-07 | `START → 1 → 3 → 4 → 6 → 8 → 9 → 11 → 13 → 14 → EXIT` | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L68 (Sai); L68→L73 (Sai); L73→L74 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-028-WB-01 | P1 | `test_c2_L73_false_non_image_ok` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_028_UploadView_post.py` | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L68 (Sai); L68→L73 (Sai); L73→L79 (Sai) | Pass |
| V2-028-WB-02 | P2 | `test_c2_L57_true_permission_denied` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_028_UploadView_post.py` | L57→L58 (Đúng) | Pass |
| V2-028-WB-03 | P3 | `test_c2_L60_true_no_file` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_028_UploadView_post.py` | L57→L59 (Sai); L60→L61 (Đúng) | Pass |
| V2-028-WB-04 | P4 | `test_c2_L62_true_size_exceeded` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_028_UploadView_post.py` | L57→L59 (Sai); L60→L62 (Sai); L62→L63 (Đúng) | Pass |
| V2-028-WB-05 | P5 | `test_c2_L66_true_content_type_not_allowed` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_028_UploadView_post.py` | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L67 (Đúng) | Pass |
| V2-028-WB-06 | P6 | `test_c2_L68_true_invalid_extension` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_028_UploadView_post.py` | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L68 (Sai); L68→L69 (Đúng) | Pass |
| V2-028-WB-07 | P7 | `test_c2_L73_true_validate_image_except` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_028_UploadView_post.py` | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L68 (Sai); L68→L73 (Sai); L73→L74 (Đúng) | Pass |
