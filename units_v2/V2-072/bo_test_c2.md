# V2-072 · `parse_attributes` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/components.py` (dòng 91–113)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_072_parse_attributes.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 15`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-072-WB-01 | `START → 1 → 2 → 3 → 5 → 7 → 9 → 2 → 10 → EXIT` | L95→L113 (thoát vòng lặp); L95→L96 (lặp); L97→L101 (Sai); L101→L108 (Sai); L108→L112 (Sai) |
| P2 | V2-072-WB-02 | `START → 1 → 2 → 3 → 4 → EXIT` | L95→L96 (lặp); L97→L98 (Đúng) |
| P3 | V2-072-WB-03 | `START → 1 → 2 → 3 → 4 → EXIT` | L95→L96 (lặp); L97→L98 (Đúng) |
| P4 | V2-072-WB-04 | `START → 1 → 2 → 3 → 5 → 6 → EXIT` | L95→L96 (lặp); L97→L101 (Sai); L101→L102 (Đúng) |
| P5 | V2-072-WB-05 | `START → 1 → 2 → 3 → 5 → 7 → 8 → EXIT ; START → 1 → 2 → 3 → 5 → 7 → 9 → 2 → 3 → 5 → 7 → 8 → EXIT` | L95→L96 (lặp); L97→L101 (Sai); L101→L108 (Sai); L108→L109 (Đúng); L108→L112 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-072-WB-01 | P1 | `test_parse_attributes_empty_and_valid_pairs` | attrs = parse_attributes(_parser(), _token("card title='Hello' count=3"), props={'title',… | assert parse_attributes(_parser(), _token('card'), props={'title'}) == {}; assert attrs == {'title': "FILTER('Hello')", 'count': 'FILTER(3)'} | L95→L113 (thoát vòng lặp); L95→L96 (lặp); L97→L101 (Sai); L101→L108 (Sai); L108→L112 (Sai) | Pass |
| V2-072-WB-02 | P2 | `test_parse_attributes_rejects_malformed_pair[card title]` | Tham số (raw_token) = 'card title'; parse_attributes(_parser(), _token(raw_token), props={'title'}) | Ném ngoại lệ (pytest.raises(TemplateSyntaxError, match='takes attribute=value pairs')) | L95→L96 (lặp); L97→L98 (Đúng) | Pass |
| V2-072-WB-03 | P3 | `test_parse_attributes_rejects_malformed_pair[card title=]` | Tham số (raw_token) = 'card title='; parse_attributes(_parser(), _token(raw_token), props={'title'}) | Ném ngoại lệ (pytest.raises(TemplateSyntaxError, match='takes attribute=value pairs')) | L95→L96 (lặp); L97→L98 (Đúng) | Pass |
| V2-072-WB-04 | P4 | `test_parse_attributes_rejects_unknown_attribute_with_and_without_slots` | parse_attributes(_parser(), _token('card foo=1'), props=()); parse_attributes(_parser(), _token('card foo=1'), props={'title'}, slots={'header', 'foot… | Ném ngoại lệ (pytest.raises(TemplateSyntaxError, match='Accepted attributes: none\\.$')); Ném ngoại lệ (pytest.raises(TemplateSyntaxError, match='Accepted attributes: title\\. Slots: footer, header\\… | L95→L96 (lặp); L97→L101 (Sai); L101→L102 (Đúng) | Pass |
| V2-072-WB-05 | P5 | `test_parse_attributes_rejects_duplicate_attribute` | parse_attributes(_parser(), _token('card title=1 title=2'), props={'title'}) | Ném ngoại lệ (pytest.raises(TemplateSyntaxError, match="attribute 'title' twice")) | L95→L96 (lặp); L97→L101 (Sai); L101→L108 (Sai); L108→L109 (Đúng); L108→L112 (Sai) | Pass |
