# V2-382 · `delete_review` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/review.py` (dòng 24–29)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_382_delete_review.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-382-WB-01 | `START → 1 → 2 → 4 → EXIT` | L27→L29 (thoát vòng lặp) |
| P2 | V2-382-WB-02 | `START → 1 → 2 → 3 → 2 → 4 → EXIT` | L27→L28 (lặp); L27→L29 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-382-WB-01 | P1 | `test_V2_382_C2_L27_loop_zero_times` | entered = _patch_atomic(monkeypatch); review = SimpleNamespace(answers=SimpleNamespace(all=MagicMock(return_value=[])), delete=… | assert delete_review(review, person=None) is None; assert entered == ['enter', 'exit']; review.delete.assert_called_once_with(log_kwargs={'person': None, 'orga': True}) | L27→L29 (thoát vòng lặp) | Pass |
| V2-382-WB-02 | P2 | `test_V2_382_C2_L27_loop_multiple_times` | entered = _patch_atomic(monkeypatch); a1 = SimpleNamespace(delete=MagicMock()); a2 = SimpleNamespace(delete=MagicMock()) (+2 thiết lập) | assert delete_review(review, person=person) is None; assert entered == ['enter', 'exit']; a1.delete.assert_called_once_with(skip_log=True) (+2 assert) | L27→L28 (lặp); L27→L29 (thoát vòng lặp) | Pass |
