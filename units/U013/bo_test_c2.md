# U013 · `WriteSessionMailForm.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/interfaces/forms/compose.py` (dòng 169–248)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U013_WriteSessionMailForm_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 29`, `E = 40`, `V(G) = 13`, `C2 = 24/24 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U013-WB-01 | `START → 1 → 3 → 4 → 6 → 7 → 8 → 9 → 11 → 12 → 11 → 16 → 12 → 13 → 12 → 15 → 13 → 11 → 13 → 14 → 16 → 17 → 18 → 19 → 23 → 24 → 23 → 27 → 24 → 25 → 24 → 26 → EXIT` | L174→L181 (Sai); L181→L182 (Đúng); L188→L189 (Đúng); L197→L198 (Đúng); L209→L210 (lặp); L209→L223 (thoát vòng lặp); L212→L213 (Đúng); L212→L219 (Sai); L213→L209 (thoát vòng lặp); L213→L214 (lặp); L223→L224 (Đúng); L228→L229 (khớp); L236→L237 (lặp); L236→L242 (thoát vòng lặp); L238→L239 (Đúng); L238→L240 (Sai) |
| P2 | U013-WB-02 | `START → 1 → 3 → 5 → 6 → 8 → 10 → 11 → 16 → 17 → 18 → 20 → 22 → 23 → 24 → 23 → 27 → 24 → 25 → EXIT` | L174→L181 (Sai); L181→L186 (Sai); L188→L196 (Sai); L197→L208 (Sai); L209→L223 (thoát vòng lặp); L223→L224 (Đúng); L228→L230 (không khớp); L230→L232 (không khớp); L236→L237 (lặp); L236→L242 (thoát vòng lặp); L238→L239 (Đúng) |
| P3 | U013-WB-03 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 10 → 11 → 12 → 11 → 16 → 12 → 15 → 16 → 18 → 20 → 21 → 23 → 24 → 23 → 27 → 24 → 26 → EXIT` | L174→L181 (Sai); L181→L186 (Sai); L188→L189 (Đúng); L197→L208 (Sai); L209→L210 (lặp); L209→L223 (thoát vòng lặp); L212→L219 (Sai); L223→L226 (Sai); L228→L230 (không khớp); L230→L231 (khớp); L236→L237 (lặp); L236→L242 (thoát vòng lặp); L238→L240 (Sai) |
| P4 | U013-WB-04 | `START → 1 → 2 → EXIT` | L174→L175 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U013-WB-01 | P1 | Kịch bản dựng trong test: write session mail form clean filters schedule slots and managed exclude | assert result is form.cleaned_data; assert sub_with_slots.event is form.event; assert sub_without_slots.event is form.event; … (+6 assert) | L174→L181 (Sai); L181→L182 (Đúng); L188→L189 (Đúng); L197→L198 (Đúng); L209→L210 (lặp); L209→L223 (thoát vòng lặp); L212→L213 (Đúng); L212→L219 (Sai); L213→L209 (thoát vòng lặp); L213→L214 (lặp); L223→L224 (Đúng); L228→L229 (khớp); L236→L237 (lặp); L236→L242 (thoát vòng lặp); L238→L239 (Đúng); L238→L240 (Sai) | Pass |
| U013-WB-02 | P2 | Kịch bản dựng trong test: write session mail form clean with added speakers only and no narrowing | assert form._recipients == [{"speaker": speaker}]; assert form.unreachable_recipients == [speaker] | L174→L181 (Sai); L181→L186 (Sai); L188→L196 (Sai); L197→L208 (Sai); L209→L223 (thoát vòng lặp); L223→L224 (Đúng); L228→L230 (không khớp); L230→L232 (không khớp); L236→L237 (lặp); L236→L242 (thoát vòng lặp); L238→L239 (Đúng) | Pass |
| U013-WB-03 | P3 | Kịch bản dựng trong test: write session mail form clean without filters or schedule and managed only | assert form._recipients == [{"submission": sub, "speaker": managed}]; assert form.unreachable_recipients == [] | L174→L181 (Sai); L181→L186 (Sai); L188→L189 (Đúng); L197→L208 (Sai); L209→L210 (lặp); L209→L223 (thoát vòng lặp); L212→L219 (Sai); L223→L226 (Sai); L228→L230 (không khớp); L230→L231 (khớp); L236→L237 (lặp); L236→L242 (thoát vòng lặp); L238→L240 (Sai) | Pass |
| U013-WB-04 | P4 | Kịch bản dựng trong test: write session mail form clean requires filter or explicit recipients | ném forms.ValidationError | L174→L175 (Đúng) | Pass |
