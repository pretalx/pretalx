# U015 · `nav_typeahead` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/typeahead.py` (dòng 84–224)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U015_nav_typeahead.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 26`, `E = 35`, `V(G) = 11`, `C2 = 20/20 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U015-WB-01 | `START → 1 → 6 → 7 → 9 → 10 → 11 → 12 → 13 → 15 → 16 → 17 → 18 → 19 → 22 → 23 → 22 → 24 → EXIT` | L104→L118 (Sai); L129→L130 (Đúng); L136→L137 (Đúng); L141→L146 (Đúng); L149→L150 (Đúng); L185→L186 (Đúng); L206→L207 (Đúng); L208→L209 (Đúng); L213→L214 (lặp); L213→L216 (thoát vòng lặp) |
| P2 | U015-WB-02 | `START → 1 → 6 → 8 → 9 → 11 → 15 → 17 → 21 → 22 → 24 → EXIT` | L104→L118 (Sai); L129→L134 (Sai); L136→L139 (Sai); L141→L184 (Sai); L185→L192 (Sai); L206→L212 (Sai); L213→L216 (thoát vòng lặp) |
| P3 | U015-WB-03 | `START → 1 → 2 → 3 → 4 → 3 → 5 → EXIT` | L104→L105 (Đúng); L106→L107 (lặp); L106→L110 (thoát vòng lặp) |
| P4 | U015-WB-04 | `START → 1 → 6 → 7 → 9 → 10 → 11 → 12 → 14 → 15 → 17 → 18 → 20 → 22 → 23 → 22 → 24 → EXIT` | L104→L118 (Sai); L129→L130 (Đúng); L136→L137 (Đúng); L141→L146 (Đúng); L149→L164 (Sai); L185→L192 (Sai); L206→L207 (Đúng); L208→L210 (Sai); L213→L214 (lặp); L213→L216 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U015-WB-01 | P1 | Kịch bản dựng trong test: long query admin with matching user and organiser in results | assert response.status_code == 200; assert data["pagination"] == {"more": True}; assert all("exact" not in item for item in data["results"]); … (+3 assert) | L104→L118 (Sai); L129→L130 (Đúng); L136→L137 (Đúng); L141→L146 (Đúng); L149→L150 (Đúng); L185→L186 (Đúng); L206→L207 (Đúng); L208→L209 (Đúng); L213→L214 (lặp); L213→L216 (thoát vòng lặp) | Pass |
| U015-WB-02 | P2 | Kịch bản dựng trong test: short query non admin invalid page | assert response.status_code == 200; assert json.loads(response.content) == { "results": [], "pagination": {"more": False}, } | L104→L118 (Sai); L129→L134 (Sai); L136→L139 (Sai); L141→L184 (Sai); L185→L192 (Sai); L206→L212 (Sai); L213→L216 (thoát vòng lặp) | Pass |
| U015-WB-03 | P3 | Kịch bản dựng trong test: empty query with more than five events | assert response.status_code == 200; assert len(data["results"]) == 5; assert all("exact" not in item for item in data["results"]); … (+2 assert) | L104→L105 (Đúng); L106→L107 (lặp); L106→L110 (thoát vòng lặp) | Pass |
| U015-WB-04 | P4 | Kịch bản dựng trong test: long query no submission events and organiser not in results | assert response.status_code == 200; assert data["results"] == [{"type": "user"}, {"type": "orga", "id": 10}]; assert data["pagination"] == {"more": False} | L104→L118 (Sai); L129→L130 (Đúng); L136→L137 (Đúng); L141→L146 (Đúng); L149→L164 (Sai); L185→L192 (Sai); L206→L207 (Đúng); L208→L210 (Sai); L213→L214 (lặp); L213→L216 (thoát vòng lặp) | Pass |
