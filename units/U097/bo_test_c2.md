# U097 · `MailDetailForm.save` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/interfaces/forms/queued_mail.py` (dòng 48–76)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U097_MailDetailForm_save.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U097-WB-01 | `START → 1 → 2 → 3 → 4 → 5 → 6 → 5 → 8 → 6 → 5 → 6 → 7 → EXIT` | L55→L56 (Đúng); L58→L59 (Đúng); L67→L68 (lặp); L67→L72 (thoát vòng lặp); L69→L67 (Sai); L69→L70 (Đúng) |
| P2 | U097-WB-02 | `START → 1 → 3 → 9 → EXIT` | L55→L57 (Sai); L58→L76 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U097-WB-01 | P1 | Kịch bản dựng trong test: mail detail form save clears text html and resolves some speakers | assert result is obj; assert form.instance.text_html is None; assert obj.to_speakers.added == [alice]; … (+2 assert) | L55→L56 (Đúng); L58→L59 (Đúng); L67→L68 (lặp); L67→L72 (thoát vòng lặp); L69→L67 (Sai); L69→L70 (Đúng) | Pass |
| U097-WB-02 | P2 | Kịch bản dựng trong test: mail detail form save unchanged keeps html and skips speaker lookup | assert result is obj; assert form.instance.text_html == "<p>cached</p>"; assert obj.to_speakers.added == []; … (+1 assert) | L55→L57 (Sai); L58→L76 (Sai) | Pass |
