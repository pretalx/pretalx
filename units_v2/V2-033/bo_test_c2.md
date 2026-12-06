# V2-033 · `send_draft` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/send.py` (dòng 53–108)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_033_send_draft.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = 20`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-033-WB-01 | `START → 1 → 3 → 5 → 6 → 7 → 6 → 8 → 12 → 13 → 14 → 13 → EXIT` | L58→L61 (Sai); L61→L66 (Sai); L69→L70 (Đúng); L69→L72 (Sai); L72→L82 (Sai); L107→L108 (Đúng); L107→thoát hàm (Sai) |
| P2 | V2-033-WB-02 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 9 → 11 → EXIT` | L58→L61 (Sai); L61→L66 (Sai); L69→L70 (Đúng); L72→L77 (Đúng); L77→L80 (Sai) |
| P3 | V2-033-WB-03 | `START → 1 → 3 → 4 → EXIT` | L58→L61 (Sai); L61→L62 (Đúng) |
| P4 | V2-033-WB-04 | `START → 1 → 2 → EXIT` | L58→L59 (Đúng) |
| P5 | V2-033-WB-05 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 9 → 10 → EXIT` | L58→L61 (Sai); L61→L66 (Sai); L69→L70 (Đúng); L72→L77 (Đúng); L77→L78 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-033-WB-01 | P1 | `test_send_draft_dispatches_logs_and_fires_post_send_with_and_without_event` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_033_send_draft.py` | L58→L61 (Sai); L61→L66 (Sai); L69→L70 (Đúng); L69→L72 (Sai); L72→L82 (Sai); L107→L108 (Đúng); L107→thoát hàm (Sai) | Pass |
| V2-033-WB-02 | P2 | `test_send_draft_returns_early_when_pre_send_already_set_sent_or_sending[2025-01-01T00:00:00Z-sent]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_033_send_draft.py` | L58→L61 (Sai); L61→L66 (Sai); L69→L70 (Đúng); L72→L77 (Đúng); L77→L80 (Sai) | Pass |
| V2-033-WB-03 | P3 | `test_send_draft_rejects_already_sent_or_sending[sending]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_033_send_draft.py` | L58→L61 (Sai); L61→L62 (Đúng) | Pass |
| V2-033-WB-04 | P4 | `test_send_draft_requires_persisted_mail` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_033_send_draft.py` | L58→L59 (Đúng) | Pass |
| V2-033-WB-05 | P5 | `test_send_draft_returns_early_when_pre_send_marks_sent_without_updating_state` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_033_send_draft.py` | L58→L61 (Sai); L61→L66 (Sai); L69→L70 (Đúng); L72→L77 (Đúng); L77→L78 (Đúng) | Pass |
