# U133 · `_remap_filter`

**Đã phủ đủ C2: 12/12 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/receivers.py`](../../../../src/pretalx/common/receivers.py) dòng 65–83 |
| Độ phức tạp Radon (CC) | 8 |
| CFG | N = 15 nút, E = 20 cạnh |
| V(G) = số quyết định + 1 | 6 + 1 = 7 (= E − N + 2 = 20 − 15 + 2) |
| Nhánh C2 | 12/12 |
| Số test case | 7 |
| File test | [`test_common_receivers_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_receivers_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
65  def _remap_filter(
66      param, values, *, track_map, submission_type_map, tag_map, question_map, option_map
67  ):
68      values = [str(value) for value in values]
69      if param == "track":
70          return param, _remap_values(values, track_map)
71      if param == "submission_type":
72          return param, _remap_values(values, submission_type_map)
73      if param == "tags":
74          return param, _remap_values(values, tag_map)
75      if param.startswith(QUESTION_PREFIX):
76          new_param = _remap_prefixed(param, QUESTION_PREFIX, question_map)
77          if not new_param:
78              return None, []
79          options = option_map.get(int(param.removeprefix(QUESTION_PREFIX)))
80          if not options:
81              return new_param, values
82          return new_param, _remap_option_values(values, options)
83      return param, values
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L68–69: if param == 'track'"}
  B2["L70: return param, _remap_values(values, track_map)"]
  B3{"L71: if param == 'submission_type'"}
  B4["L72: return param, _remap_values(values, submission_type_map)"]
  B5{"L73: if param == 'tags'"}
  B6["L74: return param, _remap_values(values, tag_map)"]
  B7{"L75: if param.startswith(QUESTION_PREFIX)"}
  B8{"L76–77: if not new_param"}
  B9["L78: return None, []"]
  B10{"L79–80: if not options"}
  B11["L81: return new_param, values"]
  B12["L82: return new_param, _remap_option_values(values, options)"]
  B13["L83: return param, values"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> EXIT
  B7 -- Đúng --> B8
  B7 -- Sai --> B13
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> EXIT
  B10 -- Đúng --> B11
  B10 -- Sai --> B12
  B11 --> EXIT
  B12 --> EXIT
  B13 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L69→L70 (Đúng) | U133-WB-06 |
| 2 | L69→L71 (Sai) | U133-WB-05, U133-WB-01, U133-WB-03, U133-WB-02, U133-WB-07, U133-WB-04 |
| 3 | L71→L72 (Đúng) | U133-WB-04 |
| 4 | L71→L73 (Sai) | U133-WB-05, U133-WB-01, U133-WB-03, U133-WB-02, U133-WB-07 |
| 5 | L73→L74 (Đúng) | U133-WB-05 |
| 6 | L73→L75 (Sai) | U133-WB-01, U133-WB-03, U133-WB-02, U133-WB-07 |
| 7 | L75→L76 (Đúng) | U133-WB-01, U133-WB-02, U133-WB-07 |
| 8 | L75→L83 (Sai) | U133-WB-03 |
| 9 | L77→L78 (Đúng) | U133-WB-02 |
| 10 | L77→L79 (Sai) | U133-WB-01, U133-WB-07 |
| 11 | L80→L81 (Đúng) | U133-WB-07 |
| 12 | L80→L82 (Sai) | U133-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U133-WB-01 | param='question_4'; values=['100', 'text-val', '999'] | expected=('question_40', ['400', 'text-val']) ¦ assert _remap_filter(param, values, **_maps()) == expected | L69→L71 (Sai); L71→L73 (Sai); L73→L75 (Sai); L75→L76 (Đúng); L77→L79 (Sai); L80→L82 (Sai) | Pass |
| U133-WB-02 | param='question_999'; values=['1'] | expected=(None, []) ¦ assert _remap_filter(param, values, **_maps()) == expected | L69→L71 (Sai); L71→L73 (Sai); L73→L75 (Sai); L75→L76 (Đúng); L77→L78 (Đúng) | Pass |
| U133-WB-03 | param='state'; values=['accepted', 'confirmed'] | expected=('state', ['accepted', 'confirmed']) ¦ assert _remap_filter(param, values, **_maps()) == expected | L69→L71 (Sai); L71→L73 (Sai); L73→L75 (Sai); L75→L83 (Sai) | Pass |
| U133-WB-04 | param='submission_type'; values=[2] | expected=('submission_type', ['20']) ¦ assert _remap_filter(param, values, **_maps()) == expected | L69→L71 (Sai); L71→L72 (Đúng) | Pass |
| U133-WB-05 | param='tags'; values=[3] | expected=('tags', ['30']) ¦ assert _remap_filter(param, values, **_maps()) == expected | L69→L71 (Sai); L71→L73 (Sai); L73→L74 (Đúng) | Pass |
| U133-WB-06 | param='track'; values=[1, 'bad', 99] | expected=('track', ['10']) ¦ assert _remap_filter(param, values, **_maps()) == expected | L69→L70 (Đúng) | Pass |
| U133-WB-07 | Kịch bản dựng trong test: question without options returns raw values | assert _remap_filter("question_4", [100, "abc"], **maps) == ( "question_40", ["100", "abc"], ) | L69→L71 (Sai); L71→L73 (Sai); L73→L75 (Sai); L75→L76 (Đúng); L77→L79 (Sai); L80→L81 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U133-WB-01: `Unit/whitebox/test_common_receivers_units.py::test_remap_filter_handles_all_filter_types[question_4-values4-expected4]`
- U133-WB-02: `Unit/whitebox/test_common_receivers_units.py::test_remap_filter_handles_all_filter_types[question_999-values3-expected3]`
- U133-WB-03: `Unit/whitebox/test_common_receivers_units.py::test_remap_filter_handles_all_filter_types[state-values5-expected5]`
- U133-WB-04: `Unit/whitebox/test_common_receivers_units.py::test_remap_filter_handles_all_filter_types[submission_type-values1-expected1]`
- U133-WB-05: `Unit/whitebox/test_common_receivers_units.py::test_remap_filter_handles_all_filter_types[tags-values2-expected2]`
- U133-WB-06: `Unit/whitebox/test_common_receivers_units.py::test_remap_filter_handles_all_filter_types[track-values0-expected0]`
- U133-WB-07: `Unit/whitebox/test_common_receivers_units.py::test_remap_filter_question_without_options_returns_raw_values`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
