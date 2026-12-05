# U008 · `SubmissionContent.form_valid` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 675–746)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U008_SubmissionContent_form_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 27`, `E = 37`, `V(G) = 12`, `C2 = 22/22 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U008-WB-01 | `START → 1 → 3 → 5 → 7 → 9 → 10 → 13 → 14 → 15 → 16 → 17 → 21 → 22 → 23 → 25 → EXIT` | L678→L680 (Sai); L680→L683 (Sai); L683→L686 (Sai); L690→L695 (Sai); L697→L698 (Đúng); L714→L715 (Đúng); L718→L719 (Đúng); L719→L720 (Đúng); L729→L730 (Đúng); L732→L746 (Sai) |
| P2 | U008-WB-02 | `START → 1 → 3 → 5 → 7 → 8 → 9 → 12 → 13 → 15 → 19 → 20 → 21 → 22 → 23 → 24 → EXIT` | L678→L680 (Sai); L680→L683 (Sai); L683→L686 (Sai); L690→L691 (Đúng); L697→L712 (Sai); L714→L716 (Sai); L718→L724 (Sai); L724→L725 (Đúng); L729→L730 (Đúng); L732→L737 (Đúng) |
| P3 | U008-WB-03 | `START → 1 → 3 → 5 → 7 → 9 → 10 → 13 → 15 → 16 → 21 → 23 → 25 → EXIT` | L678→L680 (Sai); L680→L683 (Sai); L683→L686 (Sai); L690→L695 (Sai); L697→L698 (Đúng); L714→L716 (Sai); L718→L719 (Đúng); L719→L729 (Sai); L729→L732 (Sai); L732→L746 (Sai) |
| P4 | U008-WB-04 | `START → 1 → 3 → 5 → 6 → EXIT` | L678→L680 (Sai); L680→L683 (Sai); L683→L684 (Đúng) |
| P5 | U008-WB-05 | `START → 1 → 3 → 4 → EXIT` | L678→L680 (Sai); L680→L681 (Đúng) |
| P6 | U008-WB-06 | `START → 1 → 2 → EXIT` | L678→L679 (Đúng) |
| P7 | U008-WB-07 | `START → 1 → 3 → 5 → 7 → 8 → 9 → 12 → 13 → 15 → 19 → 21 → 22 → 23 → 25 → EXIT` | L678→L680 (Sai); L680→L683 (Sai); L683→L686 (Sai); L690→L691 (Đúng); L697→L712 (Sai); L714→L716 (Sai); L718→L724 (Sai); L724→L729 (Sai); L729→L730 (Đúng); L732→L746 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U008-WB-01 | P1 | Kịch bản dựng trong test: submission content form valid create with scheduling and speaker mail error | assert response.status_code == 302; assert response.url == "/orga/submissions/SUB1/"; assert wip_calls == [(form.instance, {"room": 1})]; … (+2 assert) | L678→L680 (Sai); L680→L683 (Sai); L683→L686 (Sai); L690→L695 (Sai); L697→L698 (Đúng); L714→L715 (Đúng); L718→L719 (Đúng); L719→L720 (Đúng); L729→L730 (Đúng); L732→L746 (Sai) | Pass |
| U008-WB-02 | P2 | Kịch bản dựng trong test: submission content form valid update with formset and change logging | assert result == "super-result"; assert saved_formsets == [(formset, form.instance, "submission")]; assert len(success_msgs) == 1; … (+2 assert) | L678→L680 (Sai); L680→L683 (Sai); L683→L686 (Sai); L690→L691 (Đúng); L697→L712 (Sai); L714→L716 (Sai); L718→L724 (Sai); L724→L725 (Đúng); L729→L730 (Đúng); L732→L737 (Đúng) | Pass |
| U008-WB-03 | P3 | Kịch bản dựng trong test: submission content form valid create without speaker data | assert response.status_code == 302; assert error_msgs == []; assert success_msgs == [] | L678→L680 (Sai); L680→L683 (Sai); L683→L686 (Sai); L690→L695 (Sai); L697→L698 (Đúng); L714→L716 (Sai); L718→L719 (Đúng); L719→L729 (Sai); L729→L732 (Sai); L732→L746 (Sai) | Pass |
| U008-WB-04 | P4 | Kịch bản dựng trong test: submission content form valid invalid formset on update | assert result == ("get-fallback",); assert len(error_msgs) == 1 | L678→L680 (Sai); L680→L683 (Sai); L683→L684 (Đúng) | Pass |
| U008-WB-05 | P5 | Kịch bản dựng trong test: submission content form valid invalid questions form | assert result == ("get-fallback",); assert len(error_msgs) == 1 | L678→L680 (Sai); L680→L681 (Đúng) | Pass |
| U008-WB-06 | P6 | Kịch bản dựng trong test: submission content form valid invalid speaker form | assert result == ("invalid", form) | L678→L679 (Đúng) | Pass |
| U008-WB-07 | P7 | Kịch bản dựng trong test: submission content form valid update without formset or changes | assert result == "super-result"; assert len(success_msgs) == 1; assert logged == [] | L678→L680 (Sai); L680→L683 (Sai); L683→L686 (Sai); L690→L691 (Đúng); L697→L712 (Sai); L714→L716 (Sai); L718→L724 (Sai); L724→L729 (Sai); L729→L730 (Đúng); L732→L746 (Sai) | Pass |
