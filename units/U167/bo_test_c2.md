# U167 · `AddSpeakerForm.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/forms/submission.py` (dòng 96–133)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U167_AddSpeakerForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U167-WB-01 | `START → 1 → 3 → 4 → 6 → EXIT` | L111→L117 (Sai); L117→L118 (Đúng); L128→thoát hàm (Sai) |
| P2 | U167-WB-02 | `START → 1 → 2 → 3 → 5 → 6 → 7 → EXIT` | L111→L112 (Đúng); L117→L120 (Sai); L128→L129 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U167-WB-01 | P1 | Kịch bản dựng trong test: add speaker form init bound skips invite initial | assert "locale" not in form.fields; assert form.fields["invite_subject"].initial is None | L111→L117 (Sai); L117→L118 (Đúng); L128→thoát hàm (Sai) | Pass |
| U167-WB-02 | P2 | Kịch bản dựng trong test: add speaker form init standalone multi locale renders missing variant | assert form.invite_role == submission_forms.MailTemplateRoles.STANDALONE_SPEAKER_INVITE; assert form.fields["speaker"].widget.attrs["data-existing-selectable"] == "false"; assert form.fields["send_invite"].initial is True; … (+4 assert) | L111→L112 (Đúng); L117→L120 (Sai); L128→L129 (Đúng) | Pass |
