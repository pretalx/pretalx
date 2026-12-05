# U258 · `AnswerCreateSerializer.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/serializers/question.py` (dòng 338–353)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U258_AnswerCreateSerializer___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U258-WB-01 | `START → 1 → 3 → EXIT` | L341→L343 (Sai) |
| P2 | U258-WB-02 | `START → 1 → 2 → EXIT` | L341→L342 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U258-WB-01 | P1 | Kịch bản dựng trong test: answer create serializer init populates querysets with event | assert serializer.fields["question"].queryset == ["q1"]; assert serializer.fields["submission"].queryset == ["sub1"]; assert serializer.fields["person"].queryset == ["spk1"]; … (+2 assert) | L341→L343 (Sai) | Pass |
| U258-WB-02 | P2 | context={} | assert list(serializer.fields["question"].queryset) == []; assert list(serializer.fields["submission"].queryset) == [] | L341→L342 (Đúng) | Pass |
