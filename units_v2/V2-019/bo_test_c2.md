# U031 · `EventMiddleware.__call__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/middleware/event.py` (dòng 59–112)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U031_EventMiddleware___call.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 17`, `E = 23`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U031-WB-01 | `START → 1 → 4 → 7 → 8 → 10 → 11 → 13 → 14 → EXIT` | L77→L80 (Sai); L82→L94 (Sai); L100→L101 (Đúng); L102→L104 (Sai); L104→L105 (Đúng); L110→L111 (Đúng) |
| P2 | U031-WB-02 | `START → 1 → 4 → 5 → 7 → 10 → 11 → 13 → 15 → EXIT` | L77→L80 (Sai); L82→L88 (Đúng); L91→L94 (Sai); L100→L104 (Sai); L104→L105 (Đúng); L110→L112 (Sai) |
| P3 | U031-WB-03 | `START → 1 → 4 → 7 → 8 → 9 → EXIT` | L77→L80 (Sai); L82→L94 (Sai); L100→L101 (Đúng); L102→L103 (Đúng) |
| P4 | U031-WB-04 | `START → 1 → 4 → 5 → 6 → EXIT` | L77→L80 (Sai); L82→L88 (Đúng); L91→L92 (Đúng) |
| P5 | U031-WB-05 | `START → 1 → 3 → EXIT` | L77→L78 (Đúng) |
| P6 | U031-WB-06 | `START → 1 → 4 → 7 → 10 → 12 → 13 → 15 → EXIT` | L77→L80 (Sai); L82→L94 (Sai); L100→L104 (Sai); L104→L108 (Sai); L110→L112 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U031-WB-01 | P1 | Kịch bản dựng trong test: orga url none with event scope and exempt cors | assert result is resp; assert scoped == [{"event": ev}]; assert result["Access-Control-Allow-Origin"] == "*" | L77→L80 (Sai); L82→L94 (Sai); L100→L101 (Đúng); L102→L104 (Sai); L104→L105 (Đúng); L110→L111 (Đúng) | Pass |
| U031-WB-02 | P2 | Kịch bản dựng trong test: plugin visible and non exempt preserves existing cors | assert result["Access-Control-Allow-Origin"] == "https://custom.example" | L77→L80 (Sai); L82→L88 (Đúng); L91→L94 (Sai); L100→L104 (Sai); L104→L105 (Đúng); L110→L112 (Sai) | Pass |
| U031-WB-03 | P3 | Kịch bản dựng trong test: orga url early response updates csp | assert result is orga_resp; assert csp_calls == [orga_resp] | L77→L80 (Sai); L82→L94 (Sai); L100→L101 (Đúng); L102→L103 (Đúng) | Pass |
| U031-WB-04 | P4 | Kịch bản dựng trong test: plugin visibility check raises 404 when not in event plugins | ném Http404 | L77→L80 (Sai); L82→L88 (Đúng); L91→L92 (Đúng) | Pass |
| U031-WB-05 | P5 | Kịch bản dựng trong test: returns early on domain redirect | assert mw(request) is early_resp | L77→L78 (Đúng) | Pass |
| U031-WB-06 | P6 | Kịch bản dựng trong test: without event and non orga calls get response directly | assert result is resp; assert "Access-Control-Allow-Origin" not in result | L77→L80 (Sai); L82→L94 (Sai); L100→L104 (Sai); L104→L108 (Sai); L110→L112 (Sai) | Pass |
