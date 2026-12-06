# V2-140 · `InfoStep.is_valid` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/flow/steps.py` (dòng 163–185)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_140_InfoStep_is_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-140-WB-01 | `START → 1 → 2 → EXIT` | L165→L166 (Đúng) |
| P2 | V2-140-WB-02 | `START → 1 → 3 → 5 → 6 → 7 → EXIT` | L165→L167 (Sai); L178→L183 (Đúng) |
| P3 | V2-140-WB-03 | `START → 1 → 3 → 4 → 5 → 7 → EXIT` | L165→L167 (Sai); L178→L185 (Sai) |
| P4 | V2-140-WB-04 | `START → 1 → 3 → 5 → 7 → EXIT` | L165→L167 (Sai); L178→L185 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-140-WB-01 | P1 | `test_c2_branch_resources_disabled` | step = _StubInfoStep(enabled=False) | assert step.is_valid() is True | L165→L166 (Đúng) | Pass |
| V2-140-WB-02 | P2 | `test_c2_branch_resources_enabled_required_missing` | step = _StubInfoStep(enabled=True, required=True, has_resources=False, formset_valid=True… | assert step.is_valid() is False; assert len(step.resource_formset.non_form_errors()) == 1; assert step.cfp_session['data']['info__resources'] == {'resource-0-link': 'https://x'} | L165→L167 (Sai); L178→L183 (Đúng) | Pass |
| V2-140-WB-03 | P3 | `test_c2_branch_file_validation_error` | step = _StubInfoStep(enabled=True, required=True, has_resources=False, formset_valid=True… | assert step.is_valid() is False; assert step.resource_formset.non_form_errors() == [] | L165→L167 (Sai); L178→L185 (Sai) | Pass |
| V2-140-WB-04 | P4 | `test_c2_branch_resources_enabled_valid_no_error` | step = _StubInfoStep(enabled=True, required=True, has_resources=True, formset_valid=True) | assert step.is_valid() is True | L165→L167 (Sai); L178→L185 (Sai) | Pass |
