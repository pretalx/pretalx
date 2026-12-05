# U245 · `task_create_mails_for_template` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/tasks.py` (dòng 148–177)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U245_task_create_mails_for_template.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U245-WB-01 | `START → 2 → 3 → 4 → 3 → 6 → EXIT` | L166→L167 (Đúng); L167→L168 (lặp); L167→L173 (thoát vòng lặp) |
| P2 | U245-WB-02 | `START → 2 → 6 → EXIT` | L166→L173 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U245-WB-01 | P1 | Kịch bản dựng trong test: sends and logs failures | assert result == {"count": 2, "render_failures": 0, "skip_queue": True}; assert sent == [mail_ok]; assert logged == [("Failed to send mail %d", 12)] | L166→L167 (Đúng); L167→L168 (lặp); L167→L173 (thoát vòng lặp) | Pass |
| U245-WB-02 | P2 | Kịch bản dựng trong test: queues without sending | assert result == {"count": 1, "render_failures": 2, "skip_queue": False}; assert sent == [] | L166→L173 (Sai) | Pass |
