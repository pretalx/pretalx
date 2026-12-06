# V2-216 · `PretalxViewSetMixin.get_serializer_context` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/views/mixins.py` (dòng 51–57)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_216_PretalxViewSetMixin_get_serializer_context.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-216-WB-01 | `START → 1 → 2 → 3 → EXIT` | L55→L56 (Đúng) |
| P2 | V2-216-WB-02 | `START → 1 → 3 → EXIT` | L55→L57 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-216-WB-01 | P1 | `test_V2_216_C2_branch_L55_true_sets_override_locale` | view = _DummyViewSet(); view.api_version = '2026-01-01'; view.event = SimpleNamespace(locales=['en', 'vi']) (+2 thiết lập) | assert ctx == {'request': 'req', 'api_version': '2026-01-01', 'override_locale': 'vi'} | L55→L56 (Đúng) | Pass |
| V2-216-WB-02 | P2 | `test_V2_216_C2_branch_L55_false_skips_override_locale` | view = _DummyViewSet(); view.api_version = '2026-01-01'; view.event = SimpleNamespace(locales=['en']) (+2 thiết lập) | assert ctx == {'request': 'req', 'api_version': '2026-01-01'}; assert 'override_locale' not in ctx | L55→L57 (Sai) | Pass |
