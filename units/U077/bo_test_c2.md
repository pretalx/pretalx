# U077 · `save_draft` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/queue.py` (dòng 25–59)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U077_save_draft.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 19`, `E = 26`, `V(G) = 9`, `C2 = 16/16 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U077-WB-01 | `START → 1 → 2 → 3 → 4 → 3 → 6 → 4 → 3 → 4 → 5 → 7 → 8 → 9 → 11 → 12 → 13 → 14 → 15 → 16 → EXIT` | L31→L32 (Đúng); L33→L34 (lặp); L33→L43 (thoát vòng lặp); L34→L33 (Sai); L34→L35 (Đúng); L44→L45 (Đúng); L46→L48 (Sai); L48→L49 (Đúng); L55→L56 (Đúng); L57→L58 (Đúng) |
| P2 | U077-WB-02 | `START → 1 → 7 → 9 → 11 → 13 → 15 → 17 → EXIT` | L31→L44 (Sai); L44→L46 (Sai); L46→L48 (Sai); L48→L54 (Sai); L55→L57 (Sai); L57→L59 (Sai) |
| P3 | U077-WB-03 | `START → 1 → 2 → 3 → 4 → 3 → 6 → 4 → 5 → 7 → 9 → 10 → EXIT` | L31→L32 (Đúng); L33→L34 (lặp); L33→L43 (thoát vòng lặp); L34→L35 (Đúng); L44→L46 (Sai); L46→L47 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U077-WB-01 | P1 | Kịch bản dựng trong test: persists with to attachments speakers and submissions | assert result is mail; assert mail.to == "extra@example.com"; assert mail.attachments == [{"name": "a.txt"}]; … (+3 assert) | L31→L32 (Đúng); L33→L34 (lặp); L33→L43 (thoát vòng lặp); L34→L33 (Sai); L34→L35 (Đúng); L44→L45 (Đúng); L46→L48 (Sai); L48→L49 (Đúng); L55→L56 (Đúng); L57→L58 (Đúng) | Pass |
| U077-WB-02 | P2 | Kịch bản dựng trong test: persists with only to and no m2m | assert result is mail; assert mail.saved_force_insert is True; assert mail.to_speakers.added == []; … (+1 assert) | L31→L44 (Sai); L44→L46 (Sai); L46→L48 (Sai); L48→L54 (Sai); L55→L57 (Sai); L57→L59 (Sai) | Pass |
| U077-WB-03 | P3 | Kịch bản dựng trong test: returns none when no recipients remain | assert result is None; assert mail.saved_force_insert is None; assert logged == [ ("pretalx.mail.skipped", {"orga": True, "data": {"subject": "Hello"}}) ] | L31→L32 (Đúng); L33→L34 (lặp); L33→L43 (thoát vòng lặp); L34→L35 (Đúng); L44→L46 (Sai); L46→L47 (Đúng) | Pass |
