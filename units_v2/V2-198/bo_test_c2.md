# V2-198 · `Review.display_score` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/models/review.py` (dòng 171–177)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_198_Review_display_score.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-198-WB-01 | `START → 1 → 2 → EXIT` | L173→L174 (Đúng) |
| P2 | V2-198-WB-02 | `START → 1 → 3 → 4 → EXIT` | L173→L175 (Sai); L175→L176 (Đúng) |
| P3 | V2-198-WB-03 | `START → 1 → 3 → 5 → EXIT` | L173→L175 (Sai); L175→L177 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-198-WB-01 | P1 | `test_c2_score_is_none` | Gọi `test_c2_score_is_none` | assert Review.display_score.func(SimpleNamespace(score=None)) == '×' | L173→L174 (Đúng) | Pass |
| V2-198-WB-02 | P2 | `test_c2_score_is_integer_value` | Gọi `test_c2_score_is_integer_value` | assert Review.display_score.func(SimpleNamespace(score=Decimal('4.00'))) == '4' | L173→L175 (Sai); L175→L176 (Đúng) | Pass |
| V2-198-WB-03 | P3 | `test_c2_score_is_fractional_value` | Gọi `test_c2_score_is_fractional_value` | assert Review.display_score.func(SimpleNamespace(score=Decimal('4.25'))) == '4.25' | L173→L175 (Sai); L175→L177 (Sai) | Pass |
