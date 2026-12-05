# U262 · `TemplateFlowStep.get_context_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/flow/base.py` (dòng 113–126)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U262_TemplateFlowStep_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U262-WB-01 | `START → 1 → EXIT` | for step in self.event.cfp_flow.steps = lặp; for step in self.event.cfp_flow.steps = thoát; step.is_applicable(self.request) = Sai; step.is_applicable(self.request) = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U262-WB-01 | P1 | Kịch bản dựng trong test: template flow step get context data populates defaults | assert context["step"] is step; assert context["event"] is event; assert context["prev_url"] is None; … (+3 assert) | for step in self.event.cfp_flow.steps = lặp; for step in self.event.cfp_flow.steps = thoát; step.is_applicable(self.request) = Sai; step.is_applicable(self.request) = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`4/4`).
