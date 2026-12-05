# U249 · `MailDetail.form_valid` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/mails.py` (dòng 329–348)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U249_MailDetail_form_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 12`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U249-WB-01 | `START → 1 → 2 → 3 → 4 → 3 → 5 → EXIT` | L333→L334 (Đúng); L335→L336 (Đúng); L336→L337 (lặp); L336→L338 (thoát vòng lặp) |
| P2 | U249-WB-02 | `START → 1 → 7 → EXIT` | L333→L342 (Sai) |
| P3 | U249-WB-03 | `START → 1 → 2 → 6 → EXIT` | L333→L334 (Đúng); L335→L339 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U249-WB-01 | P1 | Kịch bản dựng trong test: mail detail form valid send action with errors | assert result.status_code == 302; assert result.url == "/orga/event/mails/outbox/"; assert recorded["error"] == ["Err 1", "Err 2"]; … (+2 assert) | L333→L334 (Đúng); L335→L336 (Đúng); L336→L337 (lặp); L336→L338 (thoát vòng lặp) | Pass |
| U249-WB-02 | P2 | Kịch bản dựng trong test: mail detail form valid save action | assert result == "super-response"; assert form.instance.event is event; assert recorded["send_draft"] == []; … (+2 assert) | L333→L342 (Sai) | Pass |
| U249-WB-03 | P3 | Kịch bản dựng trong test: mail detail form valid send action success | assert result == "super-response"; assert recorded["send_draft"] == [form.instance]; assert len(recorded["success"]) == 1; … (+2 assert) | L333→L334 (Đúng); L335→L339 (Sai) | Pass |
