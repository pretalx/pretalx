# V2-234 · `NamespacedCache.get_many` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/cache.py` (dòng 45–50)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_234_NamespacedCache_get_many.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-234-WB-01 | `START → 1 → 2 → 3 → 2 → 4 → EXIT` | L48→L49 (lặp); L48→L50 (thoát vòng lặp) |
| P2 | V2-234-WB-02 | `START → 1 → 2 → 4 → EXIT` | L48→L50 (thoát vòng lặp) |
| P3 | V2-234-WB-03 | `START → 1 → 2 → 3 → 2 → 4 → EXIT` | L48→L49 (lặp); L48→L50 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-234-WB-01 | P1 | `test_V2_234_C2_loop_2_iterations` | obj, _ = _make_stub({'p:a': 'val_a', 'p:b': 'val_b'}) | assert NamespacedCache.get_many(obj, ['a', 'b']) == {'a': 'val_a', 'b': 'val_b'} | L48→L49 (lặp); L48→L50 (thoát vòng lặp) | Pass |
| V2-234-WB-02 | P2 | `test_V2_234_C2_loop_0_iterations` | obj, captured = _make_stub({}) | assert NamespacedCache.get_many(obj, []) == {}; assert captured['prefixed'] == [] | L48→L50 (thoát vòng lặp) | Pass |
| V2-234-WB-03 | P3 | `test_V2_234_C2_loop_1_iteration` | obj, _ = _make_stub({'p:a': 'val_a'}) | assert NamespacedCache.get_many(obj, ['a']) == {'a': 'val_a'} | L48→L49 (lặp); L48→L50 (thoát vòng lặp) | Pass |
