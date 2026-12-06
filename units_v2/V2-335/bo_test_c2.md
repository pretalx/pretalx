# V2-335 · `EventWizard.dispatch` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/event.py` (dòng 615–618)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_335_EventWizard_dispatch.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-335-WB-01 | `START → 1 → 3 → EXIT` | L616→L618 (Sai) |
| P2 | V2-335-WB-02 | `START → 1 → 3 → EXIT` | L616→L618 (Sai) |
| P3 | V2-335-WB-03 | `START → 1 → 2 → EXIT` | L616→L617 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-335-WB-01 | P1 | `test_v2_335_c2_branch_false_no_permission` | view = EventWizard(); view.has_permission = lambda: False; view.organisers = SimpleNamespace(exists=lambda: False) (+2 thiết lập) | assert view.dispatch(req, 'a', b=2) == 'OK'; super_mock.assert_called_once_with(req, 'a', b=2) | L616→L618 (Sai) | Pass |
| V2-335-WB-02 | P2 | `test_v2_335_c2_branch_false_organisers_exist` | view = EventWizard(); view.has_permission = lambda: True; view.organisers = SimpleNamespace(exists=lambda: True) (+2 thiết lập) | assert view.dispatch(req) == 'OK'; super_mock.assert_called_once_with(req) | L616→L618 (Sai) | Pass |
| V2-335-WB-03 | P3 | `test_v2_335_c2_branch_true_raises_permission_denied` | view = EventWizard(); view.has_permission = lambda: True; view.organisers = SimpleNamespace(exists=lambda: False) (+1 thiết lập) | Ném ngoại lệ (pytest.raises(PermissionDenied)) | L616→L617 (Đúng) | Pass |
