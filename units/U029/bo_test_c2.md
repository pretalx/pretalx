# U029 · `SubmissionsEditView.form_valid` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 582–630)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U029_SubmissionsEditView_form_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 13`, `E = 17`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U029-WB-01 | `START → 1 → 3 → 5 → 6 → 8 → 10 → EXIT` | L583→L586 (Sai); L596→L614 (Sai); L614→L618 (Đúng); L618→L622 (Sai); L626→L628 (Sai) |
| P2 | U029-WB-02 | `START → 1 → 3 → 5 → 6 → 7 → EXIT` | L583→L586 (Sai); L596→L614 (Sai); L614→L618 (Đúng); L618→L619 (Đúng) |
| P3 | U029-WB-03 | `START → 1 → 3 → 5 → 6 → 8 → 9 → EXIT` | L583→L586 (Sai); L596→L614 (Sai); L614→L618 (Đúng); L618→L622 (Sai); L626→L627 (Đúng) |
| P4 | U029-WB-04 | `START → 1 → 3 → 4 → EXIT` | L583→L586 (Sai); L596→L605 (Đúng) |
| P5 | U029-WB-05 | `START → 1 → 2 → EXIT` | L583→L584 (Đúng) |
| P6 | U029-WB-06 | `START → 1 → 3 → 5 → 11 → EXIT` | L583→L586 (Sai); L596→L614 (Sai); L614→L629 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U029-WB-01 | P1 | access_code=None | expected_url='/restart/ev/SUB1/' ¦ assert resp.status_code == 302; assert redirects == [expected_url] | L583→L586 (Sai); L596→L614 (Sai); L614→L618 (Đúng); L618→L622 (Sai); L626→L628 (Sai) | Pass |
| U029-WB-02 | P2 | Kịch bản dựng trong test: submissions edit view form valid dedraft blocked by limit | assert resp.status_code == 302; assert ("error", "Limit reached") in msgs; assert redirects == ["/user/sub/"] | L583→L586 (Sai); L596→L614 (Sai); L614→L618 (Đúng); L618→L619 (Đúng) | Pass |
| U029-WB-03 | P3 | access_code=namespace(code='VIP') | expected_url='/restart/ev/SUB1/?access_code=VIP' ¦ assert resp.status_code == 302; assert redirects == [expected_url] | L583→L586 (Sai); L596→L614 (Sai); L614→L618 (Đúng); L618→L622 (Sai); L626→L627 (Đúng) | Pass |
| U029-WB-04 | P4 | Kịch bản dựng trong test: submissions edit view form valid logs changes for non draft | assert resp.status_code == 302; assert len(applied) == 1; assert len(logged) == 1; … (+2 assert) | L583→L586 (Sai); L596→L605 (Đúng) | Pass |
| U029-WB-05 | P5 | Kịch bản dựng trong test: submissions edit view form valid returns get on invalid formset | assert resp.content == b"invalid-formset" | L583→L584 (Đúng) | Pass |
| U029-WB-06 | P6 | Kịch bản dựng trong test: submissions edit view form valid skips log when unchanged | assert resp.status_code == 302; assert applied == []; assert logged == []; … (+2 assert) | L583→L586 (Sai); L596→L614 (Sai); L614→L629 (Sai) | Pass |
