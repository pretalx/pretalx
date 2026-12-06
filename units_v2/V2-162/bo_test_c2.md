# V2-162 · `conditional_cache_page` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/cache.py` (dòng 27–68)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_162_conditional_cache_page.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 10`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-162-WB-01 | `START → 1 → EXIT` | L49→L50 (Đúng) |
| P2 | V2-162-WB-02 | `START → 1 → EXIT` | L49→L51 (Sai); L51→L52 (Đúng) |
| P3 | V2-162-WB-03 | `START → 1 → EXIT` | L49→L51 (Sai); L51→L54 (Sai) |
| P4 | V2-162-WB-04 | `START → 1 → EXIT` | L49→L51 (Sai); L51→L54 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-162-WB-01 | P1 | `test_c2_l49_true_non_get_method` | etag_stub = MagicMock(); handler = MagicMock(return_value='post_ok'); wrapped = conditional_cache_page(60)(handler) (+1 thiết lập) | assert wrapped(req, 1, k='v') == 'post_ok'; handler.assert_called_once_with(req, 1, k='v'); etag_stub.assert_not_called() | L49→L50 (Đúng) | Pass |
| V2-162-WB-02 | P2 | `test_c2_l51_true_condition_returns_false` | etag_stub = MagicMock(); cond = MagicMock(return_value=False); handler = MagicMock(return_value='uncached') (+2 thiết lập) | assert wrapped(req, 'a') == 'uncached'; cond.assert_called_once_with(req, 'a'); handler.assert_called_once_with(req, 'a') (+1 assert) | L49→L51 (Sai); L51→L52 (Đúng) | Pass |
| V2-162-WB-03 | P3 | `test_c2_l51_false_condition_is_none` | etag_stub = MagicMock(return_value='cached_none_cond'); handler = MagicMock(); wrapped = conditional_cache_page(45)(handler) (+1 thiết lập) | assert wrapped(req) == 'cached_none_cond'; handler.assert_not_called(); etag_stub.assert_called_once() | L49→L51 (Sai); L51→L54 (Sai) | Pass |
| V2-162-WB-04 | P4 | `test_c2_l51_false_condition_returns_true` | etag_stub = MagicMock(return_value='cached_true_cond'); cond = MagicMock(return_value=True); handler = MagicMock() (+2 thiết lập) | assert wrapped(req, 7, x=2) == 'cached_true_cond'; cond.assert_called_once_with(req, 7, x=2); handler.assert_not_called() (+1 assert) | L49→L51 (Sai); L51→L54 (Sai) | Pass |
