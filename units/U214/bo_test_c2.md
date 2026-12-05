# U214 · `QuestionView.order_handler` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 261–277)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U214_QuestionView_order_handler.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U214-WB-01 | `START → 1 → 3 → 5 → 6 → 7 → EXIT` | L262→L264 (Sai); L265→L267 (Sai); L267→L268 (Đúng); L269→L270 (Đúng) |
| P2 | U214-WB-02 | `START → 1 → 3 → 4 → EXIT` | L262→L264 (Sai); L265→L266 (Đúng) |
| P3 | U214-WB-03 | `START → 1 → 2 → EXIT` | L262→L263 (Đúng) |
| P4 | U214-WB-04 | `START → 1 → 3 → 5 → 6 → 8 → EXIT` | L262→L264 (Sai); L265→L267 (Sai); L267→L268 (Đúng); L269→L271 (Sai) |
| P5 | U214-WB-05 | `START → 1 → 3 → 5 → 9 → EXIT` | L262→L264 (Sai); L265→L267 (Sai); L267→L277 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U214-WB-01 | P1 | Kịch bản dựng trong test: question view order handler invalid order returns 400 | assert response.status_code == 400; assert response.content == b"Invalid order parameter" | L262→L264 (Sai); L265→L267 (Sai); L267→L268 (Đúng); L269→L270 (Đúng) | Pass |
| U214-WB-02 | P2 | Kịch bản dựng trong test: question view order handler invalid target raises 404 | ném Http404 | L262→L264 (Sai); L265→L266 (Đúng) | Pass |
| U214-WB-03 | P3 | Kịch bản dựng trong test: question view order handler permission denied | assert view.order_handler(request) == "denied" | L262→L263 (Đúng) | Pass |
| U214-WB-04 | P4 | Kịch bản dựng trong test: question view order handler reorders and returns list | assert result == "list-response"; assert len(reordered) == 1; assert reordered[0][2] == [2, 1] | L262→L264 (Sai); L265→L267 (Sai); L267→L268 (Đúng); L269→L271 (Sai) | Pass |
| U214-WB-05 | P5 | Kịch bản dựng trong test: question view order handler without order returns list | assert view.order_handler(request) == "list-response" | L262→L264 (Sai); L265→L267 (Sai); L267→L277 (Sai) | Pass |
