# V2-153 · `CachedFile.build_absolute_url` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/models/file.py` (dòng 59–69)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_153_CachedFile_build_absolute_url.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-153-WB-01 | `START → 1 → 2 → EXIT` | L61→L62 (Đúng) |
| P2 | V2-153-WB-02 | `START → 1 → 3 → 4 → EXIT` | L61→L63 (Sai) |
| P3 | V2-153-WB-03 | `START → 1 → 3 → 4 → EXIT` | L61→L63 (Sai) |
| P4 | V2-153-WB-04 | `START → 1 → 3 → 5 → 6 → EXIT` | L61→L63 (Sai); L67→L68 (Đúng) |
| P5 | V2-153-WB-05 | `START → 1 → 3 → 5 → 7 → EXIT` | L61→L63 (Sai); L67→L69 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-153-WB-01 | P1 | `test_c2_l61_true_falsy_file_field` | req = MagicMock() | assert CachedFile.build_absolute_url(None, req) is None; req.build_absolute_uri.assert_not_called() | L61→L62 (Đúng) | Pass |
| V2-153-WB-02 | P2 | `test_c2_l65_except_attribute_error` | req = MagicMock() | assert CachedFile.build_absolute_url(object(), req) is None; req.build_absolute_uri.assert_not_called() | L61→L63 (Sai) | Pass |
| V2-153-WB-03 | P3 | `test_c2_l65_except_value_error` | req = MagicMock() | assert CachedFile.build_absolute_url(_ValueErrorFileField(), req) is None; req.build_absolute_uri.assert_not_called() | L61→L63 (Sai) | Pass |
| V2-153-WB-04 | P4 | `test_c2_l67_true_request_is_none` | file_field = SimpleNamespace(url='/media/a.png') | assert CachedFile.build_absolute_url(file_field, None) is None | L61→L63 (Sai); L67→L68 (Đúng) | Pass |
| V2-153-WB-05 | P5 | `test_c2_l67_false_returns_absolute_uri` | file_field = SimpleNamespace(url='/media/a.png'); req = MagicMock(); req.build_absolute_uri.return_value = 'https://pretalx.test/media/a.png' (+1 thiết lập) | assert result == 'https://pretalx.test/media/a.png'; req.build_absolute_uri.assert_called_once_with('/media/a.png') | L61→L63 (Sai); L67→L69 (Sai) | Pass |
