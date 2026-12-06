# V2-038 · `SubmissionStateChange.form_valid` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 254–305)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_038_SubmissionStateChange_form_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = 21`, `V(G) = 8`, `C2 = 12/12 (100.0%)`)
- Số ca kiểm thử thực tế: **7 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-038-WB-01 | `START → 1 → 2 → 3 → EXIT` | L256→L257 (Đúng); L257→L258 (Đúng) |
| P2 | V2-038-WB-02 | `START → 1 → 2 → 4 → 5 → EXIT` | L256→L257 (Đúng); L257→L265 (Sai); L265→L266 (Đúng) |
| P3 | V2-038-WB-03 | `START → 1 → 2 → 4 → 6 → 8 → 10 → 13 → EXIT` | L256→L257 (Đúng); L257→L265 (Sai); L265→L268 (Sai); L275→L278 (Sai); L292→L305 (Sai) |
| P4 | V2-038-WB-04 | `START → 1 → 6 → 7 → EXIT` | L256→L268 (Sai) |
| P5 | V2-038-WB-05 | `START → 1 → 6 → 8 → 9 → EXIT` | L256→L268 (Sai); L275→L276 (Đúng) |
| P6 | V2-038-WB-06 | `START → 1 → 6 → 8 → 10 → 11 → 12 → 13 → EXIT` | L256→L268 (Sai); L275→L278 (Sai); L292→L293 (Đúng); L298→L299 (Đúng) |
| P7 | V2-038-WB-07 | `START → 1 → 6 → 8 → 10 → 11 → 13 → EXIT` | L256→L268 (Sai); L275→L278 (Sai); L292→L293 (Đúng); L298→L305 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-038-WB-01 | P1 | `test_c2_L256_true_L257_true` | v = _make_view(state=SubmissionStates.ACCEPTED, target=SubmissionStates.ACCEPTED); SubmissionStateChange.form_valid(v, SimpleNamespace(cleaned_data={'pending': True})) | assert msg_log[0][0] == 'info' | L256→L257 (Đúng); L257→L258 (Đúng) | Pass |
| V2-038-WB-02 | P2 | `test_c2_L256_true_L257_false_L265_true` | v = _make_view(state=SubmissionStates.ACCEPTED, target=SubmissionStates.ACCEPTED, pending…; resp = SubmissionStateChange.form_valid(v, SimpleNamespace(cleaned_data={'pending': False… | assert resp['Location'] == '/ok/'; assert msg_log == [] | L256→L257 (Đúng); L257→L265 (Sai); L265→L266 (Đúng) | Pass |
| V2-038-WB-03 | P3 | `test_c2_L256_true_L265_false_L275_false_L292_false` | v = _make_view(state=SubmissionStates.ACCEPTED, target=SubmissionStates.ACCEPTED, pending…; resp = SubmissionStateChange.form_valid(v, SimpleNamespace(cleaned_data={'pending': False… | assert resp['Location'] == '/ok/'; assert msg_log == [] | L256→L257 (Đúng); L257→L265 (Sai); L265→L268 (Sai); L275→L278 (Sai); L292→L305 (Sai) | Pass |
| V2-038-WB-04 | P4 | `test_c2_L256_false_except_submission_error` | v = _make_view(state=SubmissionStates.SUBMITTED, target=SubmissionStates.ACCEPTED, do_err…; SubmissionStateChange.form_valid(v, SimpleNamespace(cleaned_data={'pending': False})) | assert msg_log == [('error', 'err')] | L256→L268 (Sai) | Pass |
| V2-038-WB-05 | P5 | `test_c2_L256_false_L275_true` | v = _make_view(state=SubmissionStates.SUBMITTED, target=SubmissionStates.ACCEPTED); resp = SubmissionStateChange.form_valid(v, SimpleNamespace(cleaned_data={'pending': True}… | assert resp['Location'] == '/ok/'; assert msg_log == [] | L256→L268 (Sai); L275→L276 (Đúng) | Pass |
| V2-038-WB-06 | P6 | `test_c2_L292_true_L298_true` | v = _make_view(state=SubmissionStates.ACCEPTED, target=SubmissionStates.REJECTED, pending…; SubmissionStateChange.form_valid(v, SimpleNamespace(cleaned_data={'pending': False})) | assert msg_log[0][0] == 'warning' | L256→L268 (Sai); L275→L278 (Sai); L292→L293 (Đúng); L298→L299 (Đúng) | Pass |
| V2-038-WB-07 | P7 | `test_c2_L292_true_L298_false` | v = _make_view(state=SubmissionStates.REJECTED, target=SubmissionStates.ACCEPTED, pending…; SubmissionStateChange.form_valid(v, SimpleNamespace(cleaned_data={'pending': False})) | assert msg_log == [] | L256→L268 (Sai); L275→L278 (Sai); L292→L293 (Đúng); L298→L305 (Sai) | Pass |
