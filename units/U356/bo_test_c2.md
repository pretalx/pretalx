# U356 · `task_send_outbox_mails` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/tasks.py` (dòng 181–199)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U356_task_send_outbox_mails.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U356-WB-01 | `START → 1 → EXIT` | requestor_id = Đúng |
| P2 | U356-WB-02 | `START → 1 → EXIT` | requestor_id = Sai |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U356-WB-01 | P1 | requestor_id=99 | assert result == {"sent": 2}; assert calls[0]["event"] is event; assert calls[0]["mail_pks"] == [1, 2]; … (+1 assert) | requestor_id = Đúng | Pass |
| U356-WB-02 | P2 | requestor_id=None | assert result == {"sent": 2}; assert calls[0]["event"] is event; assert calls[0]["mail_pks"] == [1, 2]; … (+1 assert) | requestor_id = Sai | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
