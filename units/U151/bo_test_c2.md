# U151 · `JsonSubfieldMixin.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/mixins.py` (dòng 42–56)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U151_JsonSubfieldMixin___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 15`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U151-WB-01 | `START → 1 → 2 → 1 → 6 → 2 → 4 → 6 → 7 → 6 → EXIT → 7 → 8 → EXIT` | L45→L46 (Đúng); L45→L50 (Sai); L46→L48 (Sai); L48→L50 (Sai); L50→L51 (lặp); L50→thoát hàm (thoát vòng lặp); L52→L53 (Đúng) |
| P2 | U151-WB-02 | `START → 1 → 2 → 3 → 6 → 7 → 6 → EXIT → 7 → 8 → 7 → 9 → EXIT` | L45→L46 (Đúng); L46→L47 (Đúng); L50→L51 (lặp); L50→thoát hàm (thoát vòng lặp); L52→L53 (Đúng); L52→L55 (Sai) |
| P3 | U151-WB-03 | `START → 1 → 2 → 4 → 5 → 6 → 7 → 6 → EXIT → 7 → 9 → EXIT` | L45→L46 (Đúng); L46→L48 (Sai); L48→L49 (Đúng); L50→L51 (lặp); L50→thoát hàm (thoát vòng lặp); L52→L55 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U151-WB-01 | P1 | Kịch bản dựng trong test: json subfield mixin init with existing instance and no obj | assert form.instance is instance; assert form.fields["a"].initial == "existing-a"; assert not hasattr(empty_form, "instance") | L45→L46 (Đúng); L45→L50 (Sai); L46→L48 (Sai); L48→L50 (Sai); L50→L51 (lặp); L50→thoát hàm (thoát vòng lặp); L52→L53 (Đúng) | Pass |
| U151-WB-02 | P2 | Kịch bản dựng trong test: json subfield mixin init with obj kwarg and mixed initial | assert form.instance is instance; assert form.fields["a"].initial == "saved-a"; assert form.fields["b"].initial == "default-b" | L45→L46 (Đúng); L46→L47 (Đúng); L50→L51 (lặp); L50→thoát hàm (thoát vòng lặp); L52→L53 (Đúng); L52→L55 (Sai) | Pass |
| U151-WB-03 | P3 | Kịch bản dựng trong test: json subfield mixin init with self obj and none payload | assert form.instance is instance; assert form.fields["a"].initial == "def-a"; assert form.fields["b"].initial == "def-b" | L45→L46 (Đúng); L46→L48 (Sai); L48→L49 (Đúng); L50→L51 (lặp); L50→thoát hàm (thoát vòng lặp); L52→L55 (Sai) | Pass |
