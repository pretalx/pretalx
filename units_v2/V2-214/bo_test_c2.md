# V2-214 · `RoomOrgaSerializer.update` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/serializers/room.py` (dòng 51–58)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_214_RoomOrgaSerializer_update.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-214-WB-01 | `START → 1 → 2 → 3 → EXIT` | L54→L55 (Đúng) |
| P2 | V2-214-WB-02 | `START → 1 → 3 → EXIT` | L54→L58 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-214-WB-01 | P1 | `test_V2_214_C2_branch_L54_true_availabilities_not_none` | event = SimpleNamespace(slug='conf'); instance = SimpleNamespace(pk=1); updated = SimpleNamespace(pk=1) (+6 thiết lập) | assert result is updated; super_update.assert_called_once_with(instance, {'name': 'A'}); replace_mock.assert_called_once_with(event=event, instance=updated, availabilities_data=avail_data) | L54→L55 (Đúng) | Pass |
| V2-214-WB-02 | P2 | `test_V2_214_C2_branch_L54_false_availabilities_is_none` | event = SimpleNamespace(slug='conf'); instance = SimpleNamespace(pk=2); updated = SimpleNamespace(pk=2) (+5 thiết lập) | assert result is updated; super_update.assert_called_once_with(instance, {'name': 'B'}); replace_mock.assert_not_called() | L54→L58 (Sai) | Pass |
