# V2-377 · `cfp_deadlines` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/cfp.py` (dòng 21–29)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_377_cfp_deadlines.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-377-WB-01 | `START → 1 → 2 → 3 → EXIT` | L27→L28 (Đúng) |
| P2 | V2-377-WB-02 | `START → 1 → 3 → EXIT` | L27→L29 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-377-WB-01 | P1 | `test_V2_377_C2_L27_true_with_cfp_deadline` | dt1 = datetime(2026, 5, 1, 10, 0, 0, tzinfo=timezone.utc); dt_cfp = datetime(2026, 6, 1, 10, 0, 0, tzinfo=timezone.utc); st1 = SimpleNamespace(id=1) (+3 thiết lập) | assert result == [(dt1.astimezone(TZ_PLUS2), st1), (dt1.astimezone(TZ_PLUS2), st2), (dt_cfp.astimezone(TZ_PLU… | L27→L28 (Đúng) | Pass |
| V2-377-WB-02 | P2 | `test_V2_377_C2_L27_false_without_cfp_deadline` | event = SimpleNamespace(tz=timezone.utc, cfp=SimpleNamespace(deadline=None)) | assert cfp_deadlines(event) == [] | L27→L29 (Sai) | Pass |
