# U131 · `parse_attributes` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/components.py` (dòng 91–113)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U131_parse_attributes.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| token.split_contents() (số bit thuộc tính) | P1: 0 thuộc tính → {}; P2: >=1 cặp name=value hợp lệ | - | 0, 1, 2 thuộc tính |
| dạng của mỗi bit | P1: 'name=value' (value có thể chứa '=') | P2: không có '='; P3: 'name=' value rỗng | không có biên số – chỉ phân hoạch |
| name so với props | P1: name ∈ props | P2: name ∉ props (props rỗng → 'none'); P3: name trùng lặp | không có biên số – chỉ phân hoạch |
| slots | P1: () → không in Slots; P2: có slot → in ' Slots: ...' | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U131-BB-01 | token.split_contents() (số bit thuộc tính): P2; dạng của mỗi bit: P1; name so với props: P1; slots: P2 | parser mock compile_filter; props={'href'}, slots=('body',) | token "{% link href='a=b' %}" | Trả về {'href': parser.compile_filter("'a=b'")} (tách ở dấu '=' đầu tiên) | Đúng như kết quả mong đợi | Pass |
| U131-BB-02 | dạng của mỗi bit: P2 | props={'label'} | token '{% button label %}' | TemplateSyntaxError: "{% button %} takes attribute=value pairs, but got 'label'." | Đúng như kết quả mong đợi | Pass |
| U131-BB-03 | dạng của mỗi bit: P3 | props={'label'} | token '{% button label= %}' | TemplateSyntaxError: "{% button %} takes attribute=value pairs, but got 'label='." | Đúng như kết quả mong đợi | Pass |
| U131-BB-04 | name so với props: P2; slots: P1 | props={'label','color'}, slots=() | token "{% button size='sm' %}" | TemplateSyntaxError: "{% button %} got an unknown attribute 'size'. Accepted attributes: color, label." | Đúng như kết quả mong đợi | Pass |
| U131-BB-05 | name so với props: P2 (props rỗng); slots: P2 | props=set(), slots=('footer','body') | token "{% card x='1' %}" | TemplateSyntaxError: "{% card %} got an unknown attribute 'x'. Accepted attributes: none. Slots: body, footer." | Đúng như kết quả mong đợi | Pass |
| U131-BB-06 | name so với props: P3 | props={'label'} | token "{% button label='a' label='b' %}" | TemplateSyntaxError: "{% button %} got the attribute 'label' twice." | Đúng như kết quả mong đợi | Pass |
