# V2-224 · `BaseCfPStep.get_prev_url` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/flow/base.py` (dòng 72–75)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_224_BaseCfPStep_get_prev_url.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-224-WB-01 | `START → 1 → 2 → EXIT` | L74→L75 (Đúng) |
| P2 | V2-224-WB-02 | `START → 1 → EXIT` | L74→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-224-WB-01 | P1 | `test_v2_224_c2_branch_l74_true_prev_exists` | captured = {}; prev = SimpleNamespace(get_step_url=get_step_url); step = SimpleNamespace(get_prev_applicable=lambda req: prev) (+2 thiết lập) | assert result == '/prev-step/'; assert captured['call'] == (req, {'draft': False}) | L74→L75 (Đúng) | Pass |
| V2-224-WB-02 | P2 | `test_v2_224_c2_branch_l74_false_prev_none` | step = SimpleNamespace(get_prev_applicable=lambda req: None); result = BaseCfPStep.get_prev_url(step, SimpleNamespace()) | assert result is None | L74→thoát hàm (Sai) | Pass |
