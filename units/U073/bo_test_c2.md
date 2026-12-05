# U073 · `LogMixin.get_instance_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/models/mixins.py` (dòng 128–169)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U073_LogMixin_get_instance_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 18`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U073-WB-01 | `START → 2 → 3 → 2 → 12 → 3 → 4 → 3 → 5 → 6 → 5 → 7 → 8 → 7 → 9 → 10 → 9 → 11 → EXIT` | L146→L147 (lặp); L146→L169 (thoát vòng lặp); L147→L154 (Đúng); L147→L156 (Sai); L156→L157 (Đúng); L156→L160 (Sai); L163→L164 (khớp); L163→L165 (không khớp); L165→L166 (khớp); L165→L167 (không khớp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U073-WB-01 | P1 | Kịch bản dựng trong test: handles exclusions fk file uuid and scalar fields | assert obj.get_instance_data() == { "submission": 42, "attachment": "uploads/test.pdf", "empty_file": None, "uid": str(uid), "empty_uid": None, "title": "Keynote", } | L146→L147 (lặp); L146→L169 (thoát vòng lặp); L147→L154 (Đúng); L147→L156 (Sai); L156→L157 (Đúng); L156→L160 (Sai); L163→L164 (khớp); L163→L165 (không khớp); L165→L166 (khớp); L165→L167 (không khớp) | Pass |
