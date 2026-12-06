# V2-296 · `clean_cached_files` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/receivers.py` (dòng 33–37)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_296_clean_cached_files.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-296-WB-01 | `START → 1 → 2 → 3 → 2 → EXIT` | L36→L37 (lặp); L36→thoát hàm (thoát vòng lặp) |
| P2 | V2-296-WB-02 | `START → 1 → 2 → EXIT` | L36→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-296-WB-01 | P1 | `test_V2_296_C2_loop_one_and_two_times` | cf1 = SimpleNamespace(delete=MagicMock()); _setup_stubs(monkeypatch, [cf1]); cf2, cf3 = (SimpleNamespace(delete=MagicMock()), SimpleNamespace(delete=MagicMock())) (+1 thiết lập) | assert clean_cached_files(sender=None) is None; cf1.delete.assert_called_once_with(); cf2.delete.assert_called_once_with() (+1 assert) | L36→L37 (lặp); L36→thoát hàm (thoát vòng lặp) | Pass |
| V2-296-WB-02 | P2 | `test_V2_296_C2_loop_zero_times` | _setup_stubs(monkeypatch, []) | assert clean_cached_files(sender=None) is None | L36→thoát hàm (thoát vòng lặp) | Pass |
