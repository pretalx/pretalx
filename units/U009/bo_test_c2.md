# U009 · `SubmitWizard.dispatch` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/views/wizard.py` (dòng 51–112)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U009_SubmitWizard_dispatch.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 25`, `E = 35`, `V(G) = 12`, `C2 = 22/22 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U009-WB-01 | `START → 1 → 4 → 6 → 8 → 9 → 10 → 12 → 13 → 12 → 14 → 15 → 17 → 18 → 20 → EXIT` | L54→L60 (Sai); L60→L68 (Sai); L68→L71 (Sai); L72→L73 (lặp); L73→L75 (Sai); L75→L76 (Đúng); L75→L77 (Sai); L79→L81 (Sai); L84→L91 (Đúng); L92→L95 (Sai) |
| P2 | U009-WB-02 | `START → 1 → 2 → 3 → 4 → 6 → 7 → EXIT` | L54→L55 (Đúng); L58→L59 (Đúng); L60→L68 (Sai); L68→L69 (Đúng) |
| P3 | U009-WB-03 | `START → 1 → 4 → 6 → 8 → 9 → 10 → 9 → 15 → 10 → 11 → 10 → 12 → 14 → 15 → 16 → EXIT` | L54→L60 (Sai); L60→L68 (Sai); L68→L71 (Sai); L72→L73 (lặp); L72→L79 (thoát vòng lặp); L73→L74 (Đúng); L73→L75 (Sai); L75→L77 (Sai); L79→L80 (Đúng) |
| P4 | U009-WB-04 | `START → 1 → 2 → 4 → 5 → EXIT` | L54→L55 (Đúng); L58→L60 (Sai); L60→L64 (Đúng) |
| P5 | U009-WB-05 | `START → 1 → 4 → 6 → 8 → 9 → 10 → 12 → 13 → 15 → 17 → 21 → 22 → EXIT` | L54→L60 (Sai); L60→L68 (Sai); L68→L71 (Sai); L72→L73 (lặp); L73→L75 (Sai); L75→L76 (Đúng); L79→L81 (Sai); L84→L106 (Sai); L106→L109 (Đúng) |
| P6 | U009-WB-06 | `START → 1 → 4 → 6 → 8 → 9 → 10 → 12 → 13 → 15 → 17 → 18 → 19 → EXIT` | L54→L60 (Sai); L60→L68 (Sai); L68→L71 (Sai); L72→L73 (lặp); L73→L75 (Sai); L75→L76 (Đúng); L79→L81 (Sai); L84→L91 (Đúng); L92→L94 (Đúng) |
| P7 | U009-WB-07 | `START → 1 → 4 → 6 → 8 → 9 → 10 → 12 → 13 → 15 → 17 → 21 → 23 → EXIT` | L54→L60 (Sai); L60→L68 (Sai); L68→L71 (Sai); L72→L73 (lặp); L73→L75 (Sai); L75→L76 (Đúng); L79→L81 (Sai); L84→L106 (Sai); L106→L112 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U009-WB-01 | P1 | Kịch bản dựng trong test: submit wizard dispatch post draft valid calls done with subset | assert resp.content == b"draft-done"; assert len(done_calls) == 1; assert done_calls[0][0] is True; … (+1 assert) | L54→L60 (Sai); L60→L68 (Sai); L68→L71 (Sai); L72→L73 (lặp); L73→L75 (Sai); L75→L76 (Đúng); L75→L77 (Sai); L79→L81 (Sai); L84→L91 (Đúng); L92→L95 (Sai) | Pass |
| U009-WB-02 | P2 | Kịch bản dựng trong test: submit wizard dispatch blocked by submission limit | assert resp.status_code == 302; assert resp.content == b"/ev/me/submissions/"; assert request.access_code is valid_code; … (+1 assert) | L54→L55 (Đúng); L58→L59 (Đúng); L60→L68 (Sai); L68→L69 (Đúng) | Pass |
| U009-WB-03 | P3 | Kịch bản dựng trong test: submit wizard dispatch raises 404 when step not found after prior | assert steps[1].is_before is True; ném Http404 | L54→L60 (Sai); L60→L68 (Sai); L68→L71 (Sai); L72→L73 (lặp); L72→L79 (thoát vòng lặp); L73→L74 (Đúng); L73→L75 (Sai); L75→L77 (Sai); L79→L80 (Đúng) | Pass |
| U009-WB-04 | P4 | Kịch bản dựng trong test: submit wizard dispatch closed without valid access code | assert resp.status_code == 302; assert resp.content == b"/start/ev/"; assert request.access_code is None; … (+1 assert) | L54→L55 (Đúng); L58→L60 (Sai); L60→L64 (Đúng) | Pass |
| U009-WB-05 | P5 | Kịch bản dựng trong test: submit wizard dispatch get sets csp update | assert resp.content == b"get:info"; assert resp._csp_update == {"script-src": "'self'"} | L54→L60 (Sai); L60→L68 (Sai); L68→L71 (Sai); L72→L73 (lặp); L73→L75 (Sai); L75→L76 (Đúng); L79→L81 (Sai); L84→L106 (Sai); L106→L109 (Đúng) | Pass |
| U009-WB-06 | P6 | Kịch bản dựng trong test: submit wizard dispatch post draft invalid step returns result | assert resp.content == b"post:info" | L54→L60 (Sai); L60→L68 (Sai); L68→L71 (Sai); L72→L73 (lặp); L73→L75 (Sai); L75→L76 (Đúng); L79→L81 (Sai); L84→L91 (Đúng); L92→L94 (Đúng) | Pass |
| U009-WB-07 | P7 | Kịch bản dựng trong test: submit wizard dispatch post final step calls done | assert resp.content == b"final-done"; assert done_calls == [False] | L54→L60 (Sai); L60→L68 (Sai); L68→L71 (Sai); L72→L73 (lặp); L73→L75 (Sai); L75→L76 (Đúng); L79→L81 (Sai); L84→L106 (Sai); L106→L112 (Sai) | Pass |
