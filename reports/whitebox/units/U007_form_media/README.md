# U007 · `form_media`

**Đã phủ đủ C2: 32/32 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/templatetags/form_media.py`](../../../../src/pretalx/common/templatetags/form_media.py) dòng 33–93 |
| Độ phức tạp Radon (CC) | 26 |
| CFG | N = 33 nút, E = 48 cạnh |
| V(G) = số quyết định + 1 | 16 + 1 = 17 (= E − N + 2 = 48 − 33 + 2) |
| Nhánh C2 | 32/32 |
| Số test case | 4 |
| File test | [`test_common_tt_form_media_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_tt_form_media_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
32  @register.simple_tag(takes_context=True)
33  def form_media(
34      context, always_base=False, extra_js=None, extra_css=None, table_media=False
35  ):
36      # The entire point of this tag is to make sure that all form media is merged
37      # and then only added once per template. If this tag has been invoked before,
38      # it’s a noop.
39      singleton_key = "__form_media_only_once"
40      flat_context = context.flatten()
41      if flat_context.get(singleton_key):
42          return ""
43      context[singleton_key] = True
44  
45      media = forms.Media()
46      for name, item in context.flatten().items():
47          if isinstance(item, forms.BaseFormSet):
48              # with suppress(StopIteration):
49              try:
50                  first_form = next(iter(item))
51                  media += first_form.media
52              except StopIteration:
53                  with suppress(Exception):
54                      media += item.empty_form.media
55              media = DEFAULT_FORM_MEDIA + DEFAULT_FORMSET_MEDIA + media
56          elif isinstance(item, forms.BaseForm):
57              media += item.media
58          elif isinstance(item, forms.Media):
59              media += item
60          elif isinstance(item, (list, set)) and item:
61              first_item = next(iter(item))
62              if first_item and isinstance(first_item, forms.BaseForm):
63                  if name == "extra_forms":
64                      # This is the only current case of inherently different forms
65                      # provided in a list, as these are the result of plugin hooks.
66                      for subitem in item:
67                          if isinstance(subitem, forms.BaseForm):
68                              media += subitem.media
69                  else:
70                      # For all other form lists, let's assume that they are formset-like,
71                      # and all require the same media files.
72                      media += first_item.media
73      if always_base or media._js or media._css:  # noqa: SLF001 -- Django Media internal
74          media = DEFAULT_FORM_MEDIA + media
75      if table_media:
76          table = context.get("table")
77          # Table-less filter bars (history, bulk review, mail compose) put the
78          # filterset into the context directly.
79          if context.get("filterset") or getattr(table, "filterset", None):
80              media += FILTER_MEDIA
81          if table:
82              media += DEFAULT_TABLE_MEDIA
83              if getattr(table, "configuration_form", None):
84                  media += table.configuration_form.media
85              if getattr(table, "exportable", False):
86                  media += table.export_form.media + table.export_form.columns_form.media
87      if extra_js:
88          media += forms.Media(
89              js=[forms.Script(js, defer="") for js in extra_js.split(",")]
90          )
91      if extra_css:
92          media += forms.Media(css={"all": extra_css.split(",")})
93      return media
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L39–41: if flat_context.get(singleton_key)"}
  B2["L42: return #quot;#quot;"]
  B3["L43–45: context[singleton_key] = True … media = forms.Media()"]
  B4{"L46–47: if isinstance(item, forms.BaseFormSet)"}
  B5["L49–51: try: … media += first_form.media"]
  B6["L52–54: except StopIteration: … media += item.empty_form.media"]
  B7["L55: media = DEFAULT_FORM_MEDIA + DEFAULT_FORMSET_MEDIA + media"]
  B8{"L56: if isinstance(item, forms.BaseForm)"}
  B9["L57: media += item.media"]
  B10{"L58: if isinstance(item, forms.Media)"}
  B11["L59: media += item"]
  B12{"L60: if isinstance(item, (list, set)) and item"}
  B13{"L61–62: if first_item and isinstance(first_item, forms.BaseForm)"}
  B14{"L63: if name == 'extra_forms'"}
  B15{"L66: for subitem in item"}
  B16{"L67: if isinstance(subitem, forms.BaseForm)"}
  B17["L68: media += subitem.media"]
  B18["L72: media += first_item.media"]
  B19{"L75: if table_media"}
  B20{"L76–79: if context.get('filterset') or getattr(table, 'filterset', …"}
  B21["L80: media += FILTER_MEDIA"]
  B22{"L81: if table"}
  B23{"L82–83: if getattr(table, 'configuration_form', None)"}
  B24["L84: media += table.configuration_form.media"]
  B25{"L85: if getattr(table, 'exportable', False)"}
  B26["L86: media += table.export_form.media + table.export_form.column…"]
  B27{"L87: if extra_js"}
  B28["L88: media += forms.Media("]
  B29{"L91: if extra_css"}
  B30["L92: media += forms.Media(css={#quot;all#quot;: extra_css.split(#quot;,#quot;)})"]
  B31["L93: return media"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> B4
  B4 -- Đúng --> B5
  B4 -- Sai --> B8
  B5 --> B7
  B6 --> B7
  B7 --> B4
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B4
  B10 -- Đúng --> B11
  B10 -- Sai --> B12
  B11 --> B4
  B12 -- Sai --> B4
  B12 -- Đúng --> B13
  B13 -- Sai --> B4
  B13 -- Đúng --> B14
  B14 -- Đúng --> B15
  B14 -- Sai --> B18
  B15 -- thoát vòng lặp --> B4
  B15 -- lặp --> B16
  B16 -- Sai --> B15
  B16 -- Đúng --> B17
  B17 --> B15
  B18 --> B4
  B19 -- Đúng --> B20
  B19 -- Sai --> B27
  B20 -- Đúng --> B21
  B20 -- Sai --> B22
  B21 --> B22
  B22 -- Đúng --> B23
  B22 -- Sai --> B27
  B23 -- Đúng --> B24
  B23 -- Sai --> B25
  B24 --> B25
  B25 -- Đúng --> B26
  B25 -- Sai --> B27
  B26 --> B27
  B27 -- Đúng --> B28
  B27 -- Sai --> B29
  B28 --> B29
  B29 -- Đúng --> B30
  B29 -- Sai --> B31
  B30 --> B31
  B31 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L41→L42 (Đúng) | U007-WB-04 |
| 2 | L41→L43 (Sai) | U007-WB-01, U007-WB-02, U007-WB-03 |
| 3 | L47→L49 (Đúng) | U007-WB-01 |
| 4 | L47→L56 (Sai) | U007-WB-01, U007-WB-02, U007-WB-03 |
| 5 | L56→L57 (Đúng) | U007-WB-01 |
| 6 | L56→L58 (Sai) | U007-WB-01, U007-WB-02, U007-WB-03 |
| 7 | L58→L59 (Đúng) | U007-WB-01 |
| 8 | L58→L60 (Sai) | U007-WB-01, U007-WB-02, U007-WB-03 |
| 9 | L60→L46 (Sai) | U007-WB-01, U007-WB-02, U007-WB-03 |
| 10 | L60→L61 (Đúng) | U007-WB-01 |
| 11 | L62→L46 (Sai) | U007-WB-01 |
| 12 | L62→L63 (Đúng) | U007-WB-01 |
| 13 | L63→L66 (Đúng) | U007-WB-01 |
| 14 | L63→L72 (Sai) | U007-WB-01 |
| 15 | L66→L46 (thoát vòng lặp) | U007-WB-01 |
| 16 | L66→L67 (lặp) | U007-WB-01 |
| 17 | L67→L66 (Sai) | U007-WB-01 |
| 18 | L67→L68 (Đúng) | U007-WB-01 |
| 19 | L75→L76 (Đúng) | U007-WB-02, U007-WB-03 |
| 20 | L75→L87 (Sai) | U007-WB-01 |
| 21 | L79→L80 (Đúng) | U007-WB-02 |
| 22 | L79→L81 (Sai) | U007-WB-03 |
| 23 | L81→L82 (Đúng) | U007-WB-02, U007-WB-03 |
| 24 | L81→L87 (Sai) | U007-WB-03 |
| 25 | L83→L84 (Đúng) | U007-WB-02 |
| 26 | L83→L85 (Sai) | U007-WB-03 |
| 27 | L85→L86 (Đúng) | U007-WB-02 |
| 28 | L85→L87 (Sai) | U007-WB-03 |
| 29 | L87→L88 (Đúng) | U007-WB-02 |
| 30 | L87→L91 (Sai) | U007-WB-01, U007-WB-03 |
| 31 | L91→L92 (Đúng) | U007-WB-02 |
| 32 | L91→L93 (Sai) | U007-WB-01, U007-WB-03 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U007-WB-01 | Kịch bản dựng trong test: collects formsets forms media and lists | assert str(DEFAULT_FORM_MEDIA._js[0]) in js_paths; assert str(DEFAULT_FORMSET_MEDIA._js[0]) in js_paths; assert any("sample/form.js" in path for path in js_paths); … (+2 assert) | L41→L43 (Sai); L47→L49 (Đúng); L47→L56 (Sai); L56→L57 (Đúng); L56→L58 (Sai); L58→L59 (Đúng); L58→L60 (Sai); L60→L46 (Sai); L60→L61 (Đúng); L62→L46 (Sai); L62→L63 (Đúng); L63→L66 (Đúng); L63→L72 (Sai); L66→L46 (thoát vòng lặp); L66→L67 (lặp); L67→L66 (Sai); L67→L68 (Đúng); L75→L87 (Sai); L87→L91 (Sai); L91→L93 (Sai) | Pass |
| U007-WB-02 | Kịch bản dựng trong test: table media with filterset config export and extras | assert str(FILTER_MEDIA._js[0]) in js_paths; assert str(DEFAULT_TABLE_MEDIA._js[0]) in js_paths; assert any("sample/form.js" in path for path in js_paths); … (+6 assert) | L41→L43 (Sai); L47→L56 (Sai); L56→L58 (Sai); L58→L60 (Sai); L60→L46 (Sai); L75→L76 (Đúng); L79→L80 (Đúng); L81→L82 (Đúng); L83→L84 (Đúng); L85→L86 (Đúng); L87→L88 (Đúng); L91→L92 (Đúng) | Pass |
| U007-WB-03 | Kịch bản dựng trong test: table media without table or optional features | assert res_no_table._js == []; assert str(DEFAULT_TABLE_MEDIA._js[0]) in [str(j) for j in res_plain._js]; assert str(FILTER_MEDIA._js[0]) not in [str(j) for j in res_plain._js] | L41→L43 (Sai); L47→L56 (Sai); L56→L58 (Sai); L58→L60 (Sai); L60→L46 (Sai); L75→L76 (Đúng); L79→L81 (Sai); L81→L82 (Đúng); L81→L87 (Sai); L83→L85 (Sai); L85→L87 (Sai); L87→L91 (Sai); L91→L93 (Sai) | Pass |
| U007-WB-04 | Kịch bản dựng trong test: is noop when already rendered | assert form_media(context, always_base=True) == "" | L41→L42 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U007-WB-01: `Unit/whitebox/test_common_tt_form_media_units.py::test_form_media_collects_formsets_forms_media_and_lists`
- U007-WB-02: `Unit/whitebox/test_common_tt_form_media_units.py::test_form_media_table_media_with_filterset_config_export_and_extras`
- U007-WB-03: `Unit/whitebox/test_common_tt_form_media_units.py::test_form_media_table_media_without_table_or_optional_features`
- U007-WB-04: `Unit/whitebox/test_common_tt_form_media_units.py::test_form_media_is_noop_when_already_rendered`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
