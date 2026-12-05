# U021 · `ApiPermission._has_permission` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/permissions.py` (dòng 29–85)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U021_ApiPermission__has_permission.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 19`, `E = 28`, `V(G) = 11`, `C2 = 20/20 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U021-WB-01 | `START → 1 → 2 → 3 → 5 → 10 → 13 → 15 → 17 → EXIT` | L38→L39 (Đúng); L39→L40 (Đúng); L40→L46 (Sai); L46→L64 (Sai); L65→L70 (Sai); L70→L75 (Sai); L82→L85 (Sai) |
| P2 | U021-WB-02 | `START → 1 → 2 → 7 → 10 → 11 → 13 → 14 → EXIT` | L38→L39 (Đúng); L39→L50 (Sai); L50→L64 (Sai); L65→L66 (Đúng); L67→L70 (Sai); L70→L73 (Đúng) |
| P3 | U021-WB-03 | `START → 1 → 2 → 7 → 8 → 9 → EXIT` | L38→L39 (Đúng); L39→L50 (Sai); L50→L58 (Đúng); L62→L63 (Đúng) |
| P4 | U021-WB-04 | `START → 1 → 13 → 15 → 16 → EXIT` | L38→L70 (Sai); L70→L75 (Sai); L82→L83 (Đúng) |
| P5 | U021-WB-05 | `START → 1 → 2 → 3 → 5 → 10 → 11 → 12 → EXIT` | L38→L39 (Đúng); L39→L40 (Đúng); L40→L46 (Sai); L46→L64 (Sai); L65→L66 (Đúng); L67→L68 (Đúng) |
| P6 | U021-WB-06 | `START → 1 → 2 → 3 → 4 → EXIT` | L38→L39 (Đúng); L39→L40 (Đúng); L40→L41 (Đúng) |
| P7 | U021-WB-07 | `START → 1 → 2 → 3 → 5 → 6 → EXIT` | L38→L39 (Đúng); L39→L40 (Đúng); L40→L46 (Sai); L46→L49 (Đúng) |
| P8 | U021-WB-08 | `START → 1 → 2 → 7 → 8 → 10 → 13 → 15 → 17 → EXIT` | L38→L39 (Đúng); L39→L50 (Sai); L50→L58 (Đúng); L62→L64 (Sai); L65→L70 (Sai); L70→L75 (Sai); L82→L85 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U021-WB-01 | P1 | only_reviewer=False; can_view_names=False | expected=True ¦ assert ( api_permissions.ApiPermission()._has_permission(view, None, request) is expected ) | L38→L39 (Đúng); L39→L40 (Đúng); L40→L46 (Sai); L46→L64 (Sai); L65→L70 (Sai); L70→L75 (Sai); L82→L85 (Sai) | Pass |
| U021-WB-02 | P2 | Kịch bản dựng trong test: token without event or organiser skips scope checks | assert api_permissions.ApiPermission()._has_permission(view, None, request) is True | L38→L39 (Đúng); L39→L50 (Sai); L50→L64 (Sai); L65→L66 (Đúng); L67→L70 (Sai); L70→L73 (Đúng) | Pass |
| U021-WB-03 | P3 | coverage={'total': 0, 'uncovered': 0} | expected=False ¦ assert ( api_permissions.ApiPermission()._has_permission(view, None, request) is expected ) | L38→L39 (Đúng); L39→L50 (Sai); L50→L58 (Đúng); L62→L63 (Đúng) | Pass |
| U021-WB-04 | P4 | Kịch bản dựng trong test: without permission map uses model perm | assert api_permissions.ApiPermission()._has_permission(view, obj, request) is False; assert perm_calls == [("model:view", obj)] | L38→L70 (Sai); L70→L75 (Sai); L82→L83 (Đúng) | Pass |
| U021-WB-05 | P5 | Kịch bản dựng trong test: token endpoint denied returns false | assert api_permissions.ApiPermission()._has_permission(view, None, request) is False | L38→L39 (Đúng); L39→L40 (Đúng); L40→L46 (Sai); L46→L64 (Sai); L65→L66 (Đúng); L67→L68 (Đúng) | Pass |
| U021-WB-06 | P6 | Kịch bản dựng trong test: token event not in limit events returns false | assert api_permissions.ApiPermission()._has_permission(view, None, request) is False | L38→L39 (Đúng); L39→L40 (Đúng); L40→L41 (Đúng) | Pass |
| U021-WB-07 | P7 | only_reviewer=True; can_view_names=False | expected=False ¦ assert ( api_permissions.ApiPermission()._has_permission(view, None, request) is expected ) | L38→L39 (Đúng); L39→L40 (Đúng); L40→L46 (Sai); L46→L49 (Đúng) | Pass |
| U021-WB-08 | P8 | coverage={'total': 2, 'uncovered': 0} | expected=True ¦ assert ( api_permissions.ApiPermission()._has_permission(view, None, request) is expected ) | L38→L39 (Đúng); L39→L50 (Sai); L50→L58 (Đúng); L62→L64 (Sai); L65→L70 (Sai); L70→L75 (Sai); L82→L85 (Sai) | Pass |
