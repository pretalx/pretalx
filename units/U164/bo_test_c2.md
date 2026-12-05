# U164 · `AsyncTaskProgressMixin._check_task_progress` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 719–748)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U164_AsyncTaskProgressMixin__check_task_progress.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 18`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U164-WB-01 | `START → 1 → 2 → 4 → 5 → 7 → EXIT` | L723→L724 (Đúng); L724→L728 (Sai); L731→L733 (Sai) |
| P2 | U164-WB-02 | `START → 1 → 8 → 10 → 12 → EXIT` | L723→L736 (Sai); L741→L744 (Sai); L744→L748 (Sai) |
| P3 | U164-WB-03 | `START → 1 → 2 → 3 → 5 → 6 → EXIT` | L723→L724 (Đúng); L724→L725 (Đúng); L731→L732 (Đúng) |
| P4 | U164-WB-04 | `START → 1 → 8 → 9 → 10 → 11 → EXIT` | L723→L736 (Sai); L741→L742 (Đúng); L744→L745 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U164-WB-01 | P1 | successful=False; is_htmx_req=False | expected_url='/task-error/' ¦ assert len(success_calls) == (1 if successful else 0); assert len(error_calls) == (0 if successful else 1); assert response.content == f"htmx:{expected_url}".encode(); … (+2 assert) | L723→L724 (Đúng); L724→L728 (Sai); L731→L733 (Sai) | Pass |
| U164-WB-02 | P2 | state='PENDING'; info=None; is_htmx_req=False | expected_tpl='orga/includes/async_task_waiting.html' ¦ assert response.content == expected_tpl.encode(); assert rendered[0][1]["progress"] == 50; assert "progress" not in rendered[0][1] | L723→L736 (Sai); L741→L744 (Sai); L744→L748 (Sai) | Pass |
| U164-WB-03 | P3 | successful=True; is_htmx_req=True | expected_url='/success/done/' ¦ assert len(success_calls) == (1 if successful else 0); assert len(error_calls) == (0 if successful else 1); assert response.content == f"htmx:{expected_url}".encode(); … (+2 assert) | L723→L724 (Đúng); L724→L725 (Đúng); L731→L732 (Đúng) | Pass |
| U164-WB-04 | P4 | state='PROGRESS'; info={'progress': 50}; is_htmx_req=True | expected_tpl='orga/includes/async_progress.html#progress' ¦ assert response.content == expected_tpl.encode(); assert rendered[0][1]["progress"] == 50; assert "progress" not in rendered[0][1] | L723→L736 (Sai); L741→L742 (Đúng); L744→L745 (Đúng) | Pass |
