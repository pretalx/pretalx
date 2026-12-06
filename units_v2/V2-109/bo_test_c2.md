# V2-109 · `get_event_access_user` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 121–150)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_109_get_event_access_user.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-109-WB-01 | `START → 1 → 2 → EXIT` | L126→L127 (Đúng) |
| P2 | V2-109-WB-02 | `START → 1 → 3 → 7 → 8 → 9 → EXIT` | L126→L129 (Sai); L131→L147 (Sai); L147→L148 (Đúng) |
| P3 | V2-109-WB-03 | `START → 1 → 3 → 4 → 5 → 7 → 9 → EXIT` | L126→L129 (Sai); L131→L141 (Đúng); L147→L149 (Sai) |
| P4 | V2-109-WB-04 | `START → 1 → 3 → 4 → 6 → 7 → 8 → 9 → EXIT` | L126→L129 (Sai); L131→L141 (Đúng); L147→L148 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-109-WB-01 | P1 | `test_c2_cached_branch` | marker = SimpleNamespace(is_authenticated=True); req = SimpleNamespace(event_access_user=marker) | assert mixins.get_event_access_user(req) is marker | L126→L127 (Đúng) | Pass |
| V2-109-WB-02 | P2 | `test_c2_condition_false_sets_none` | req = _req(is_auth=True, session={'pretalx_event_access_7': 'k'}) | assert mixins.get_event_access_user(req) is None; assert req.event_access_user is None | L126→L129 (Sai); L131→L147 (Sai); L147→L148 (Đúng) | Pass |
| V2-109-WB-03 | P3 | `test_c2_condition_true_success_authenticated` | user = SimpleNamespace(is_authenticated=True); req = _req(session={'pretalx_event_access_7': 'pk'}) | monkeypatch.setattr(mixins, 'assert_session_not_expired', lambda s: None); assert mixins.get_event_access_user(req) is user; assert req.event_access_user is user | L126→L129 (Sai); L131→L141 (Đúng); L147→L149 (Sai) | Pass |
| V2-109-WB-04 | P4 | `test_c2_condition_true_exception_and_unauthenticated` | req = _req(session={'pretalx_event_access_7': 'pk'}) | assert mixins.get_event_access_user(req) is None; assert req.event_access_user is None | L126→L129 (Sai); L131→L141 (Đúng); L147→L148 (Đúng) | Pass |
