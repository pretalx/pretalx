# U145 · `_signup_capacity_warnings` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/domain/warnings.py` (dòng 138–168)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U145_signup_capacity_warnings.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U145-WB-01 | `START → 1 → 3 → 4 → 5 → 7 → 8 → EXIT` | L139→L145 (Sai); L146→L147 (Đúng); L148→L150 (Sai); L151→L152 (Đúng) |
| P2 | U145-WB-02 | `START → 1 → 3 → 5 → 6 → EXIT` | L139→L145 (Sai); L146→L148 (Sai); L148→L149 (Đúng) |
| P3 | U145-WB-03 | `START → 1 → 2 → EXIT` | L139→L144 (Đúng) |
| P4 | U145-WB-04 | `START → 1 → 3 → 5 → 7 → 9 → EXIT` | L139→L145 (Sai); L146→L148 (Sai); L148→L150 (Sai); L151→L153 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U145-WB-01 | P1 | flag=True; room=namespace(name='R', capacity=10); requires_signup=True; annotated=None; cap=None | expected_len=0 ¦ assert len(result) == expected_len; assert result[0]["type"] == "signup_room_too_small" | L139→L145 (Sai); L146→L147 (Đúng); L148→L150 (Sai); L151→L152 (Đúng) | Pass |
| U145-WB-02 | P2 | flag=True; room=namespace(name='R', capacity=10); requires_signup=True; annotated=False; cap=20 | expected_len=0 ¦ assert len(result) == expected_len; assert result[0]["type"] == "signup_room_too_small" | L139→L145 (Sai); L146→L148 (Sai); L148→L149 (Đúng) | Pass |
| U145-WB-03 | P3 | flag=False; room=namespace(name='R', capacity=10); requires_signup=True; annotated=None; cap=20 | expected_len=0 ¦ assert len(result) == expected_len; assert result[0]["type"] == "signup_room_too_small" | L139→L144 (Đúng) | Pass |
| U145-WB-04 | P4 | flag=True; room=namespace(name='R', capacity=10); requires_signup=False; annotated=True; cap=20 | expected_len=1 ¦ assert len(result) == expected_len; assert result[0]["type"] == "signup_room_too_small" | L139→L145 (Sai); L146→L148 (Sai); L148→L150 (Sai); L151→L153 (Sai) | Pass |
