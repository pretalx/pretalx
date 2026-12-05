# U179 · `SpeakerOrgaSerializer.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/serializers/speaker.py` (dòng 115–124)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U179_SpeakerOrgaSerializer___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 14`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U179-WB-01 | `START → 1 → 2 → 3 → 2 → EXIT → 3 → 4 → 3 → 5 → 7 → 2 → EXIT` | L117→L118 (Đúng); L118→L119 (lặp); L118→thoát hàm (thoát vòng lặp); L119→L120 (Đúng); L119→L121 (Sai); L121→L123 (Sai); L123→L118 (Sai) |
| P2 | U179-WB-02 | `START → 1 → 2 → 3 → 2 → EXIT → 3 → 4 → 3 → 5 → 6 → EXIT` | L117→L118 (Đúng); L118→L119 (lặp); L118→thoát hàm (thoát vòng lặp); L119→L120 (Đúng); L119→L121 (Sai); L121→L122 (Đúng) |
| P3 | U179-WB-03 | `START → 1 → 2 → 3 → 2 → EXIT → 3 → 4 → 3 → 5 → 7 → 8 → EXIT` | L117→L118 (Đúng); L118→L119 (lặp); L118→thoát hàm (thoát vòng lặp); L119→L120 (Đúng); L119→L121 (Sai); L121→L123 (Sai); L123→L124 (Đúng) |
| P4 | U179-WB-04 | `START → 1 → EXIT` | L117→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U179-WB-01 | P1 | request_availabilities=True; require_availabilities=False | expected_present=True; expected_required=False ¦ assert ("availabilities" in serializer.fields) is expected_present; assert serializer.fields["availabilities"].required is expected_required | L117→L118 (Đúng); L118→L119 (lặp); L118→thoát hàm (thoát vòng lặp); L119→L120 (Đúng); L119→L121 (Sai); L121→L123 (Sai); L123→L118 (Sai) | Pass |
| U179-WB-02 | P2 | request_availabilities=False; require_availabilities=False | expected_present=False; expected_required=None ¦ assert ("availabilities" in serializer.fields) is expected_present; assert serializer.fields["availabilities"].required is expected_required | L117→L118 (Đúng); L118→L119 (lặp); L118→thoát hàm (thoát vòng lặp); L119→L120 (Đúng); L119→L121 (Sai); L121→L122 (Đúng) | Pass |
| U179-WB-03 | P3 | request_availabilities=True; require_availabilities=True | expected_present=True; expected_required=True ¦ assert ("availabilities" in serializer.fields) is expected_present; assert serializer.fields["availabilities"].required is expected_required | L117→L118 (Đúng); L118→L119 (lặp); L118→thoát hàm (thoát vòng lặp); L119→L120 (Đúng); L119→L121 (Sai); L121→L123 (Sai); L123→L124 (Đúng) | Pass |
| U179-WB-04 | P4 | Kịch bản dựng trong test: speaker orga serializer init without event keeps availabilities | assert "availabilities" in serializer.fields; assert serializer.fields["availabilities"].required is False | L117→thoát hàm (Sai) | Pass |
