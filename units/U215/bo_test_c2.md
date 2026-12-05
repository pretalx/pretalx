# U215 · `ReviewSubmission.form_valid` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/review.py` (dòng 679–691)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U215_ReviewSubmission_form_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U215-WB-01 | `START → 1 → 3 → 5 → 7 → EXIT` | L680→L683 (Sai); L683→L686 (Sai); L689→L691 (Sai) |
| P2 | U215-WB-02 | `START → 1 → 2 → EXIT` | L680→L681 (Đúng) |
| P3 | U215-WB-03 | `START → 1 → 3 → 4 → EXIT` | L680→L683 (Sai); L683→L684 (Đúng) |
| P4 | U215-WB-04 | `START → 1 → 3 → 5 → 6 → EXIT` | L680→L683 (Sai); L683→L686 (Sai); L689→L690 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U215-WB-01 | P1 | has_tags_form=False | assert result == "super-valid"; assert view.qform.review is form.instance; assert saved == (["qform", "tags"] if has_tags_form else ["qform"]) | L680→L683 (Sai); L683→L686 (Sai); L689→L691 (Sai) | Pass |
| U215-WB-02 | P2 | Kịch bản dựng trong test: review submission form valid invalid qform | assert view.form_valid(form) == ("invalid", form); assert len(error_msgs) == 1 | L680→L681 (Đúng) | Pass |
| U215-WB-03 | P3 | Kịch bản dựng trong test: review submission form valid invalid tags form | assert view.form_valid(form) == ("invalid", form); assert len(error_msgs) == 1 | L680→L683 (Sai); L683→L684 (Đúng) | Pass |
| U215-WB-04 | P4 | has_tags_form=True | assert result == "super-valid"; assert view.qform.review is form.instance; assert saved == (["qform", "tags"] if has_tags_form else ["qform"]) | L680→L683 (Sai); L683→L686 (Sai); L689→L690 (Đúng) | Pass |
