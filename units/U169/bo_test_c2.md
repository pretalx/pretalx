# U169 · `QuestionView.get_context_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 383–413)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U169_QuestionView_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 16`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U169-WB-01 | `START → 1 → 3 → 6 → 8 → 9 → EXIT` | L386→L389 (Sai); L389→L397 (Sai); L397→L400 (Sai); L409→L410 (Đúng) |
| P2 | U169-WB-02 | `START → 1 → 2 → 3 → 4 → 6 → 7 → EXIT` | L386→L387 (Đúng); L389→L390 (Đúng); L394→L397 (Sai); L397→L398 (Đúng) |
| P3 | U169-WB-03 | `START → 1 → 2 → 3 → 4 → 5 → 6 → 7 → EXIT` | L386→L387 (Đúng); L389→L390 (Đúng); L394→L395 (Đúng); L397→L398 (Đúng) |
| P4 | U169-WB-04 | `START → 1 → 3 → 6 → 8 → 10 → EXIT` | L386→L389 (Sai); L389→L397 (Sai); L397→L400 (Sai); L409→L413 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U169-WB-01 | P1 | Kịch bản dựng trong test: question view get context data detail with object | assert json.loads(ctx["grouped_answers_json"]) == [{"answer": "Yes", "count": 2}]; assert ctx["base_search_url"] == "/search/"; assert ctx["filterset"] == "flt"; … (+1 assert) | L386→L389 (Sai); L389→L397 (Sai); L397→L400 (Sai); L409→L410 (Đúng) | Pass |
| U169-WB-02 | P2 | has_create_permission=False | assert ctx["formset"] == "fs"; assert slug in ctx["tablist"]; assert ctx["tables"] == {slug: "tbl"}; … (+3 assert) | L386→L387 (Đúng); L389→L390 (Đúng); L394→L397 (Sai); L397→L398 (Đúng) | Pass |
| U169-WB-03 | P3 | has_create_permission=True | assert ctx["formset"] == "fs"; assert slug in ctx["tablist"]; assert ctx["tables"] == {slug: "tbl"}; … (+3 assert) | L386→L387 (Đúng); L389→L390 (Đúng); L394→L395 (Đúng); L397→L398 (Đúng) | Pass |
| U169-WB-04 | P4 | Kịch bản dựng trong test: question view get context data update with object non detail | assert ctx["grouped_answers_json"] == "[]"; assert "base_search_url" not in ctx | L386→L389 (Sai); L389→L397 (Sai); L397→L400 (Sai); L409→L413 (Sai) | Pass |
