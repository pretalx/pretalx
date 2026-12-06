# V2-170 · `send_outbox_mails` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/queue.py` (dòng 175–194)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_170_send_outbox_mails.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-170-WB-01 | `START → 1 → 2 → 3 → 5 → 2 → 7 → EXIT` | L186→L187 (lặp); L186→L194 (thoát vòng lặp); L191→L186 (Sai) |
| P2 | V2-170-WB-02 | `START → 1 → 2 → 3 → 4 → 5 → 6 → 2 → 7 → EXIT ; START → 1 → 2 → 3 → 5 → 6 → 2 → 7 → EXIT` | L186→L187 (lặp); L186→L194 (thoát vòng lặp); L191→L192 (Đúng) |
| P3 | V2-170-WB-03 | `START → 1 → 2 → 7 → EXIT` | L186→L194 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-170-WB-01 | P1 | `test_c2_loop_without_progress` | sent = []; ev = _make_event([SimpleNamespace(pk=1)]) | assert queue_domain.send_outbox_mails(event=ev, mail_pks=[1], progress=None) == {'count': 1}; assert sent == [1] | L186→L187 (lặp); L186→L194 (thoát vòng lặp); L191→L186 (Sai) | Pass |
| V2-170-WB-02 | P2 | `test_c2_loop_with_progress_and_exception` | logged = []; prog = []; ev = _make_event([SimpleNamespace(pk=1), SimpleNamespace(pk=2)]) (+1 thiết lập) | assert res == {'count': 2}; assert logged == [('Failed to send mail %d', 1)]; assert prog == [(1, 2), (2, 2)] | L186→L187 (lặp); L186→L194 (thoát vòng lặp); L191→L192 (Đúng) | Pass |
| V2-170-WB-03 | P3 | `test_c2_loop_zero_times` | Gọi `test_c2_loop_zero_times` | assert queue_domain.send_outbox_mails(event=_make_event([]), mail_pks=[]) == {'count': 0} | L186→L194 (thoát vòng lặp) | Pass |
