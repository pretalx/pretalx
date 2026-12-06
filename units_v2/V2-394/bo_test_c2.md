# V2-394 · `Submission.does_accept_feedback` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 598–602)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_394_Submission_does_accept_feedback.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-394-WB-01 | `START → 1 → 2 → EXIT` | L600→L601 (Đúng) |
| P2 | V2-394-WB-02 | `START → 1 → 3 → EXIT` | L600→L602 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-394-WB-01 | P1 | `test_V2_394_C2_L600_true_slot_and_start_present` | sub_past = SimpleNamespace(slot=SimpleNamespace(start=datetime(2026, 6, 1, 11, 0, 0, tzin…; sub_future = SimpleNamespace(slot=SimpleNamespace(start=datetime(2026, 6, 1, 13, 0, 0, tz… | assert Submission.does_accept_feedback.func(sub_past) is True; assert Submission.does_accept_feedback.func(sub_future) is False | L600→L601 (Đúng) | Pass |
| V2-394-WB-02 | P2 | `test_V2_394_C2_L600_false_slot_or_start_missing` | Gọi `test_V2_394_C2_L600_false_slot_or_start_missing` | assert Submission.does_accept_feedback.func(SimpleNamespace(slot=None)) is False; assert Submission.does_accept_feedback.func(SimpleNamespace(slot=SimpleNamespace(start=None))) is False | L600→L602 (Sai) | Pass |
