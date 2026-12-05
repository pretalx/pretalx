# U062 · `FormLoggingMixin.form_valid` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/generic.py` (dòng 134–168)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U062_FormLoggingMixin_form_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 17`, `E = 23`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U062-WB-01 | `START → 1 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → 12 → 13 → EXIT` | L137→L142 (Sai); L143→L148 (Đúng); L154→L155 (Đúng); L157→L158 (Đúng); L159→L160 (Đúng); L163→L164 (Đúng) |
| P2 | U062-WB-02 | `START → 1 → 5 → 7 → 8 → 9 → 10 → 12 → 14 → EXIT` | L137→L142 (Sai); L143→L151 (Sai); L154→L155 (Đúng); L157→L158 (Đúng); L159→L162 (Sai); L163→L167 (Sai) |
| P3 | U062-WB-03 | `START → 1 → 2 → 3 → EXIT` | L137→L138 (Đúng); L138→L139 (Đúng) |
| P4 | U062-WB-04 | `START → 1 → 5 → 7 → 9 → 15 → EXIT` | L137→L142 (Sai); L143→L151 (Sai); L154→L157 (Sai); L157→L168 (Sai) |
| P5 | U062-WB-05 | `START → 1 → 2 → 4 → EXIT` | L137→L138 (Đúng); L138→L140 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U062-WB-01 | P1 | Kịch bản dựng trong test: form logging mixin form valid logs old and new data with super | assert result == "super-saved"; assert len(success_calls) == 1; assert success_calls[0][0] is view.request; … (+1 assert) | L137→L142 (Sai); L143→L148 (Đúng); L154→L155 (Đúng); L157→L158 (Đúng); L159→L160 (Đúng); L163→L164 (Đúng) | Pass |
| U062-WB-02 | P2 | Kịch bản dựng trong test: form logging mixin form valid logs without instance data | assert result == "ok"; assert obj.logged == [(".create", {"person": "carol", "orga": True})] | L137→L142 (Sai); L143→L151 (Sai); L154→L155 (Đúng); L157→L158 (Đúng); L159→L162 (Sai); L163→L167 (Sai) | Pass |
| U062-WB-03 | P3 | Kịch bản dựng trong test: form logging mixin form valid skip logging with super | assert view.form_valid(form, skip_logging=True) == "super-result" | L137→L138 (Đúng); L138→L139 (Đúng) | Pass |
| U062-WB-04 | P4 | Kịch bản dựng trong test: form logging mixin form valid without super without message and no log | assert response.status_code == 302; assert response["Location"] == "/next/"; assert success_calls == [] | L137→L142 (Sai); L143→L151 (Sai); L154→L157 (Sai); L157→L168 (Sai) | Pass |
| U062-WB-05 | P5 | Kịch bản dựng trong test: form logging mixin form valid skip logging without super | assert response.status_code == 302; assert response["Location"] == "/done/"; assert view.object is instance; … (+1 assert) | L137→L138 (Đúng); L138→L140 (Sai) | Pass |
