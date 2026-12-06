# V2-135 · `get_api_version_from_request` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/versions.py` (dòng 54–67)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_135_get_api_version_from_request.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-135-WB-01 | `START → 1 → 2 → EXIT` | L60→L61 (Đúng) |
| P2 | V2-135-WB-02 | `START → 1 → 3 → 4 → 5 → EXIT` | L60→L63 (Sai); L63→L64 (Đúng) |
| P3 | V2-135-WB-03 | `START → 1 → 3 → 5 → EXIT` | L60→L63 (Sai); L63→L67 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-135-WB-01 | P1 | `test_V2_135_C2_branch_L60_true_unsupported` | req = SimpleNamespace(headers={'pretalx-version': 'bad'}, auth=None); get_api_version_from_request(req) | Ném ngoại lệ (pytest.raises(exceptions.APIException, match='bad:bad')) | L60→L61 (Đúng) | Pass |
| V2-135-WB-02 | P2 | `test_V2_135_C2_branch_L60_false_L63_true` | auth = SimpleNamespace(version='', save=MagicMock()); req = SimpleNamespace(headers={'pretalx-version': 'v2'}, auth=auth) | assert get_api_version_from_request(req) == 'v2'; assert auth.version == 'v2'; auth.save.assert_called_once_with(update_fields=['version']) | L60→L63 (Sai); L63→L64 (Đúng) | Pass |
| V2-135-WB-03 | P3 | `test_V2_135_C2_branch_L60_false_L63_false` | req = SimpleNamespace(headers={}, auth=None) | assert get_api_version_from_request(req) == versions_module.CURRENT_VERSION | L60→L63 (Sai); L63→L67 (Sai) | Pass |
