# V2-141 · `ProfileStep.set_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/flow/steps.py` (dòng 427–438)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_141_ProfileStep_set_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 6`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-141-WB-01 | `START → 1 → EXIT` | L433→thoát hàm (Sai) |
| P2 | V2-141-WB-02 | `START → 1 → EXIT` | L433→thoát hàm (Sai) |
| P3 | V2-141-WB-03 | `START → 1 → 2 → EXIT` | L433→L434 (Đúng); L435→thoát hàm (Sai) |
| P4 | V2-141-WB-04 | `START → 1 → 2 → EXIT` | L433→L434 (Đúng); L435→thoát hàm (Sai) |
| P5 | V2-141-WB-05 | `START → 1 → 2 → 3 → EXIT` | L433→L434 (Đúng); L435→L436 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-141-WB-01 | P1 | `test_profile_step_set_data_persists_non_keep_avatar_action[None-None]` | Tham số (request_obj, expected_action) = (None, None); step = ProfileStep(SimpleNamespace()); step.cfp_session = {'data': {}, 'files': {}}; step.set_data({'name': 'Speaker'}) (+1 thiết lập) | assert 'avatar_action' not in profile_data; assert profile_data['avatar_action'] == expected_action | L433→thoát hàm (Sai) | Pass |
| V2-141-WB-02 | P2 | `test_profile_step_set_data_persists_non_keep_avatar_action[request_obj1-None]` | Tham số (request_obj, expected_action) = (RequestFactory().get('/profile/'), None); step = ProfileStep(SimpleNamespace()); step.cfp_session = {'data': {}, 'files': {}}; step.set_data({'name': 'Speaker'}) (+1 thiết lập) | assert 'avatar_action' not in profile_data; assert profile_data['avatar_action'] == expected_action | L433→thoát hàm (Sai) | Pass |
| V2-141-WB-03 | P3 | `test_profile_step_set_data_persists_non_keep_avatar_action[request_obj2-None]` | Tham số (request_obj, expected_action) = (RequestFactory().post('/profile/', {}), None); step = ProfileStep(SimpleNamespace()); step.cfp_session = {'data': {}, 'files': {}}; step.set_data({'name': 'Speaker'}) (+1 thiết … | assert 'avatar_action' not in profile_data; assert profile_data['avatar_action'] == expected_action | L433→L434 (Đúng); L435→thoát hàm (Sai) | Pass |
| V2-141-WB-04 | P4 | `test_profile_step_set_data_persists_non_keep_avatar_action[request_obj3-None]` | Tham số (request_obj, expected_action) = (RequestFactory().post('/profile/', {'avatar_action': 'keep'}), None); step = ProfileStep(SimpleNamespace()); step.cfp_session = {'data': {}, 'files': {}}; step.set_data({'name':… | assert 'avatar_action' not in profile_data; assert profile_data['avatar_action'] == expected_action | L433→L434 (Đúng); L435→thoát hàm (Sai) | Pass |
| V2-141-WB-05 | P5 | `test_profile_step_set_data_persists_non_keep_avatar_action[request_obj4-upload]` | Tham số (request_obj, expected_action) = (RequestFactory().post('/profile/', {'avatar_action': 'upload'}), 'upload'); step = ProfileStep(SimpleNamespace()); step.cfp_session = {'data': {}, 'files': {}}; step.set_data({'… | assert 'avatar_action' not in profile_data; assert profile_data['avatar_action'] == expected_action | L433→L434 (Đúng); L435→L436 (Đúng) | Pass |
