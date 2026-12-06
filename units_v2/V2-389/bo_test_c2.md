# V2-389 · `ReviewPhase.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/models/review.py` (dòng 266–271)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_389_ReviewPhase_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-389-WB-01 | `START → 1 → EXIT` | L268→thoát hàm (Sai) |
| P2 | V2-389-WB-02 | `START → 1 → 2 → EXIT` | L268→L269 (Đúng) |
| P3 | V2-389-WB-03 | `START → 1 → EXIT` | L268→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-389-WB-01 | P1 | `test_V2_389_C2_L268_false_missing_bound` | super_clean = MagicMock(); phase = ReviewPhase(start=None, end=datetime(2026, 6, 2, 0, 0, 0, tzinfo=timezone.utc)) | assert phase.clean() is None; super_clean.assert_called_once_with() | L268→thoát hàm (Sai) | Pass |
| V2-389-WB-02 | P2 | `test_V2_389_C2_L268_true_start_after_end` | super_clean = MagicMock(); phase = ReviewPhase(start=datetime(2026, 6, 2, 0, 0, 0, tzinfo=timezone.utc), end=datetim…; phase.clean() | Ném ngoại lệ (pytest.raises(ValidationError)); assert 'end' in exc_info.value.message_dict; super_clean.assert_called_once_with() | L268→L269 (Đúng) | Pass |
| V2-389-WB-03 | P3 | `test_V2_389_C2_L268_false_start_before_or_equal_end` | super_clean = MagicMock(); phase = ReviewPhase(start=datetime(2026, 6, 1, 0, 0, 0, tzinfo=timezone.utc), end=datetim… | assert phase.clean() is None; super_clean.assert_called_once_with() | L268→thoát hàm (Sai) | Pass |
