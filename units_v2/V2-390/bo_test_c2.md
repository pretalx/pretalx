# V2-390 · `SubmissionQuerySet.with_current_slots` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 67–76)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_390_SubmissionQuerySet_with_current_slots.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-390-WB-01 | `START → 1 → 2 → EXIT` | L68→L69 (Đúng) |
| P2 | V2-390-WB-02 | `START → 1 → 3 → EXIT` | L68→L70 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-390-WB-01 | P1 | `test_V2_390_C2_L68_true_no_current_schedule` | qs = SimpleNamespace(prefetch_related=MagicMock()); event = SimpleNamespace(current_schedule=None); result = SubmissionQuerySet.with_current_slots(qs, event) | assert result is qs; qs.prefetch_related.assert_not_called() | L68→L69 (Đúng) | Pass |
| V2-390-WB-02 | P2 | `test_V2_390_C2_L68_false_has_current_schedule` | talks_qs = object(); prefetch_obj = object(); prefetch_cls = MagicMock(return_value=prefetch_obj) (+5 thiết lập) | assert result is expected_qs; talks.select_related.assert_called_once_with('room'); prefetch_cls.assert_called_once_with('slots', queryset=talks_qs, to_attr='_prefetched_current_slots') (+1 assert) | L68→L70 (Sai) | Pass |
