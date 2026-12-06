# V2-006 · `WriteSessionMailForm.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/interfaces/forms/compose.py` (dòng 169–248)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_006_WriteSessionMailForm_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 29`, `E = 40`, `V(G) = 13`, `C2 = 24/24 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-006-WB-01 | `START → 1 → 3 → 4 → 6 → 7 → 9 → 10 → 12 → 13 → 12 → 18 → 14 → 15 → 14 → 17 → 15 → 12 → 15 → 16 → 18 → 19 → 21 → 22 → 26 → 27 → 26 → 31 → 28 → 29 → 28 → 30 → EXIT` | L174→L181 (Sai); L181→L182 (Đúng); L188→L189 (Đúng); L197→L198 (Đúng); L209→L210 (lặp); L209→L223 (thoát vòng lặp); L212→L213 (Đúng); L212→L219 (Sai); L213→L209 (thoát vòng lặp); L213→L214 (lặp); L223→L224 (Đúng); L228→L229 (khớp); L236→L237 (lặp); L236→L242 (thoát vòng lặp); L238→L239 (Đúng); L238→L240 (Sai) |
| P2 | V2-006-WB-02 | `START → 1 → 3 → 5 → 6 → 8 → 9 → 11 → 12 → 18 → 19 → 21 → 23 → 25 → 26 → 27 → 26 → 31 → 28 → 29 → EXIT` | L174→L181 (Sai); L181→L186 (Sai); L188→L196 (Sai); L197→L208 (Sai); L209→L223 (thoát vòng lặp); L223→L224 (Đúng); L228→L230 (không khớp); L230→L232 (không khớp); L236→L237 (lặp); L236→L242 (thoát vòng lặp); L238→L239 (Đúng) |
| P3 | V2-006-WB-03 | `START → 1 → 3 → 5 → 6 → 7 → 9 → 11 → 12 → 13 → 12 → 18 → 14 → 17 → 18 → 20 → 21 → 23 → 24 → 26 → 27 → 26 → 31 → 28 → 30 → EXIT` | L174→L181 (Sai); L181→L186 (Sai); L188→L189 (Đúng); L197→L208 (Sai); L209→L210 (lặp); L209→L223 (thoát vòng lặp); L212→L219 (Sai); L223→L226 (Sai); L228→L230 (không khớp); L230→L231 (khớp); L236→L237 (lặp); L236→L242 (thoát vòng lặp); L238→L240 (Sai) |
| P4 | V2-006-WB-04 | `START → 1 → 2 → EXIT` | L174→L175 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-006-WB-01 | P1 | `test_write_session_mail_form_clean_filters_schedule_slots_and_managed_exclude` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_006_WriteSessionMailForm_clean.py` | L174→L181 (Sai); L181→L182 (Đúng); L188→L189 (Đúng); L197→L198 (Đúng); L209→L210 (lặp); L209→L223 (thoát vòng lặp); L212→L213 (Đúng); L212→L219 (Sai); L213→L209 (thoát vòng lặp); L213→L214 (lặp); L223→L224 (Đúng); L228→L229 (khớp); L236→L237 (lặp); L236→L242 (thoát vòng lặp); L238→L239 (Đúng); L238→L240 (Sai) | Pass |
| V2-006-WB-02 | P2 | `test_write_session_mail_form_clean_with_added_speakers_only_and_no_narrowing` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_006_WriteSessionMailForm_clean.py` | L174→L181 (Sai); L181→L186 (Sai); L188→L196 (Sai); L197→L208 (Sai); L209→L223 (thoát vòng lặp); L223→L224 (Đúng); L228→L230 (không khớp); L230→L232 (không khớp); L236→L237 (lặp); L236→L242 (thoát vòng lặp); L238→L239 (Đúng) | Pass |
| V2-006-WB-03 | P3 | `test_write_session_mail_form_clean_without_filters_or_schedule_and_managed_only` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_006_WriteSessionMailForm_clean.py` | L174→L181 (Sai); L181→L186 (Sai); L188→L189 (Đúng); L197→L208 (Sai); L209→L210 (lặp); L209→L223 (thoát vòng lặp); L212→L219 (Sai); L223→L226 (Sai); L228→L230 (không khớp); L230→L231 (khớp); L236→L237 (lặp); L236→L242 (thoát vòng lặp); L238→L240 (Sai) | Pass |
| V2-006-WB-04 | P4 | `test_write_session_mail_form_clean_requires_filter_or_explicit_recipients` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_006_WriteSessionMailForm_clean.py` | L174→L175 (Đúng) | Pass |
