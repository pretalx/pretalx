# V2-084 · `CfPEditorMixin.get_step_context` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 894–930)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_084_CfPEditorMixin_get_step_context.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 15`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-084-WB-01 | `START → 1 → 2 → EXIT` | L896→L897 (Đúng) |
| P2 | V2-084-WB-02 | `START → 1 → 3 → 4 → 10 → EXIT` | L896→L899 (Sai); L908→L909 (khớp) |
| P3 | V2-084-WB-03 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 7 → 10 → EXIT` | L896→L899 (Sai); L908→L912 (không khớp); L912→L913 (khớp); L916→L920 (lặp); L916→L930 (thoát vòng lặp) |
| P4 | V2-084-WB-04 | `START → 1 → 3 → 5 → 9 → 10 → EXIT` | L896→L899 (Sai); L908→L912 (không khớp); L912→L926 (không khớp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-084-WB-01 | P1 | `test_V2_084_C2_branch_step_not_found` | view = _make_view({}) | assert CfPEditorMixin.get_step_context(view, 'missing') == {'error': 'Step not found', 'step_id': 'missing'} | L896→L897 (Đúng) | Pass |
| V2-084-WB-02 | P2 | `test_V2_084_C2_branch_step_user` | step = SimpleNamespace(label='User'); view = _make_view({CfPFlow.STEP_USER: step}); ctx = CfPEditorMixin.get_step_context(view, CfPFlow.STEP_USER) | assert ctx['is_static'] is True; assert ctx['fields'] == [] | L896→L899 (Sai); L908→L909 (khớp) | Pass |
| V2-084-WB-03 | P3 | `test_V2_084_C2_branch_step_questions_loop` | step = SimpleNamespace(label='Questions'); view = _make_view({CfPFlow.STEP_QUESTIONS: step}); ctx = CfPEditorMixin.get_step_context(view, CfPFlow.STEP_QUESTIONS) | assert ctx['is_questions'] is True; assert ctx['submission_questions'] == [(QuestionTarget.SUBMISSION, True)]; assert ctx['inactive_speaker_questions'] == [(QuestionTarget.SPEAKER, False)] | L896→L899 (Sai); L908→L912 (không khớp); L912→L913 (khớp); L916→L920 (lặp); L916→L930 (thoát vòng lặp) | Pass |
| V2-084-WB-04 | P4 | `test_V2_084_C2_branch_default_case` | step = SimpleNamespace(label='Info'); view = _make_view({'info': step}); ctx = CfPEditorMixin.get_step_context(view, 'info') | assert ctx['is_static'] is False; assert ctx['fields'] == ['f1']; assert ctx['available_fields'] == ['a1'] | L896→L899 (Sai); L908→L912 (không khớp); L912→L926 (không khớp) | Pass |
