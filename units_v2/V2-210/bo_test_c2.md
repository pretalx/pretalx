# U314 · `FeedbackWriteSerializer.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/serializers/feedback.py` (dòng 26–30)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U314_FeedbackWriteSerializer___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U314-WB-01 | `START → 1 → 2 → EXIT` | L28→L29 (Đúng) |
| P2 | U314-WB-02 | `START → 1 → EXIT` | L28→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U314-WB-01 | P1 | Kịch bản dựng trong test: feedback write serializer init with event sets querysets | assert serializer.fields["submission"].queryset is talks_qs; assert serializer.fields["speaker"].queryset is speakers_qs | L28→L29 (Đúng) | Pass |
| U314-WB-02 | P2 | Kịch bản dựng trong test: feedback write serializer init without event keeps empty querysets | assert list(serializer.fields["submission"].queryset) == []; assert list(serializer.fields["speaker"].queryset) == [] | L28→thoát hàm (Sai) | Pass |
