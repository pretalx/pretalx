# U260 · `QuestionViewSet.icon` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/views/question.py` (dòng 138–146)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U260_QuestionViewSet_icon.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U260-WB-01 | `START → 1 → 2 → EXIT` | L143→L144 (Đúng) |
| P2 | U260-WB-02 | `START → 1 → 3 → EXIT` | L143→L146 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U260-WB-01 | P1 | show_icon=False; icon='bsky' | assert response.status_code == 404 | L143→L144 (Đúng) | Pass |
| U260-WB-02 | P2 | Kịch bản dựng trong test: question icon returns svg for known icon | assert response.status_code == 200; assert response["Content-Type"] == "image/svg+xml"; assert response.content.decode() == question_views.PLATFORM_ICONS[icon_name] | L143→L146 (Sai) | Pass |
