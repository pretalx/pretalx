# V2-028 · `UploadView.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/views/upload.py` (dòng 56–88)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_028_UploadView_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 22`, `V(G) = 8`, `C2 = 12/12 (100.0%)`)
- Số ca kiểm thử thực tế: **8 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-028-WB-01 | `START → 1 → 2 → EXIT` | L57→L58 (Đúng) |
| P2 | V2-028-WB-02 | `START → 1 → 3 → 4 → EXIT` | L57→L59 (Sai); L60→L61 (Đúng) |
| P3 | V2-028-WB-03 | `START → 1 → 3 → 5 → 6 → EXIT` | L57→L59 (Sai); L60→L62 (Sai); L62→L63 (Đúng) |
| P4 | V2-028-WB-04 | `START → 1 → 3 → 5 → 7 → 8 → EXIT` | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L67 (Đúng) |
| P5 | V2-028-WB-05 | `START → 1 → 3 → 5 → 7 → 9 → 10 → EXIT` | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L68 (Sai); L68→L69 (Đúng) |
| P6 | V2-028-WB-06 | `START → 1 → 3 → 5 → 7 → 9 → 11 → 12 → 13 → EXIT` | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L68 (Sai); L68→L73 (Sai); L73→L74 (Đúng) |
| P7 | V2-028-WB-07 | `START → 1 → 3 → 5 → 7 → 9 → 11 → 12 → 14 → EXIT` | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L68 (Sai); L68→L73 (Sai); L73→L74 (Đúng) |
| P8 | V2-028-WB-08 | `START → 1 → 3 → 5 → 7 → 9 → 11 → 14 → EXIT` | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L68 (Sai); L68→L73 (Sai); L73→L79 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-028-WB-01 | P1 | `test_c2_L57_true_permission_denied` | UploadView.post(_view(), _req(can_write=False)) | Ném ngoại lệ (pytest.raises(PermissionDenied)) | L57→L58 (Đúng) | Pass |
| V2-028-WB-02 | P2 | `test_c2_L60_true_no_file` | UploadView.post(_view(), _req(file_obj=None)) | Ném ngoại lệ (pytest.raises(ValidationError)) | L57→L59 (Sai); L60→L61 (Đúng) | Pass |
| V2-028-WB-03 | P3 | `test_c2_L62_true_size_exceeded` | f = SimpleNamespace(size=1001, content_type='application/pdf', name='a.pdf'); UploadView.post(_view(), _req(file_obj=f)) | Ném ngoại lệ (pytest.raises(ValidationError)) | L57→L59 (Sai); L60→L62 (Sai); L62→L63 (Đúng) | Pass |
| V2-028-WB-04 | P4 | `test_c2_L66_true_content_type_not_allowed` | f = SimpleNamespace(size=10, content_type='text/html', name='a.html'); UploadView.post(_view(), _req(file_obj=f)) | Ném ngoại lệ (pytest.raises(ValidationError)) | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L67 (Đúng) | Pass |
| V2-028-WB-05 | P5 | `test_c2_L68_true_invalid_extension` | f = SimpleNamespace(size=10, content_type='application/pdf', name='a.txt'); UploadView.post(_view(), _req(file_obj=f)) | Ném ngoại lệ (pytest.raises(ValidationError)) | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L68 (Sai); L68→L69 (Đúng) | Pass |
| V2-028-WB-06 | P6 | `test_c2_L73_true_validate_image_except` | f = SimpleNamespace(size=10, content_type='image/png', name='a.png'); UploadView.post(_view(), _req(file_obj=f)) | Ném ngoại lệ (pytest.raises(ValidationError)) | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L68 (Sai); L68→L73 (Sai); L73→L74 (Đúng) | Pass |
| V2-028-WB-07 | P7 | `test_c2_L73_true_validate_image_ok` | f = SimpleNamespace(size=10, content_type='image/png', name='a.png'); resp = UploadView.post(_view(), _req(file_obj=f)) | assert resp.status_code == 201; assert resp.data == {'id': 'file:cf-c2'} | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L68 (Sai); L68→L73 (Sai); L73→L74 (Đúng) | Pass |
| V2-028-WB-08 | P8 | `test_c2_L73_false_non_image_ok` | f = SimpleNamespace(size=10, content_type='application/pdf', name='a.pdf'); resp = UploadView.post(_view(), _req(file_obj=f)) | assert resp.status_code == 201; assert resp.data == {'id': 'file:cf-c2'} | L57→L59 (Sai); L60→L62 (Sai); L62→L65 (Sai); L66→L68 (Sai); L68→L73 (Sai); L73→L79 (Sai) | Pass |
