# U131 · `parse_attributes` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/components.py` (dòng 91–113)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U131_parse_attributes.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 15`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U131-WB-01 | `START → 2 → 10 → 2 → 3 → 5 → 7 → 9 → EXIT` | L95→L113 (thoát vòng lặp); L95→L96 (lặp); L97→L101 (Sai); L101→L108 (Sai); L108→L112 (Sai) |
| P2 | U131-WB-02 | `START → 2 → 3 → 5 → 7 → 8 → 7 → 9 → EXIT` | L95→L96 (lặp); L97→L101 (Sai); L101→L108 (Sai); L108→L109 (Đúng); L108→L112 (Sai) |
| P3 | U131-WB-03 | `START → 2 → 3 → 4 → EXIT` | L95→L96 (lặp); L97→L98 (Đúng) |
| P4 | U131-WB-04 | `START → 2 → 3 → 5 → 6 → EXIT` | L95→L96 (lặp); L97→L101 (Sai); L101→L102 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U131-WB-01 | P1 | Kịch bản dựng trong test: empty and valid pairs | assert parse_attributes(_parser(), _token("card"), props={"title"}) == {}; assert attrs == {"title": "FILTER('Hello')", "count": "FILTER(3)"} | L95→L113 (thoát vòng lặp); L95→L96 (lặp); L97→L101 (Sai); L101→L108 (Sai); L108→L112 (Sai) | Pass |
| U131-WB-02 | P2 | Kịch bản dựng trong test: rejects duplicate attribute | ném TemplateSyntaxError | L95→L96 (lặp); L97→L101 (Sai); L101→L108 (Sai); L108→L109 (Đúng); L108→L112 (Sai) | Pass |
| U131-WB-03 | P3 | raw_token='card title=' | ném TemplateSyntaxError | L95→L96 (lặp); L97→L98 (Đúng) | Pass |
| U131-WB-04 | P4 | Kịch bản dựng trong test: rejects unknown attribute with and without slots | ném TemplateSyntaxError | L95→L96 (lặp); L97→L101 (Sai); L101→L102 (Đúng) | Pass |
