# U061 · `RequestRequire.__init__`

**Đã phủ đủ C2: 18/18 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/cfp/forms.py`](../../../../src/pretalx/cfp/forms.py) dòng 103–158 |
| Độ phức tạp Radon (CC) | 13 |
| CFG | N = 18 nút, E = 26 cạnh |
| V(G) = số quyết định + 1 | 9 + 1 = 10 (= E − N + 2 = 26 − 18 + 2) |
| Nhánh C2 | 18/18 |
| Số test case | 2 |
| File test | [`test_U061_RequestRequire___init.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U061_RequestRequire___init.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
103      def __init__(self, *args, **kwargs):
104          super().__init__(*args, **kwargs)
105          count_in = self.event.cfp.settings["count_length_in"]
106          for key in self.Meta.request_require:
107              visibility = self.event.cfp.fields.get(key, default_fields()[key])[
108                  "visibility"
109              ]
110              if visibility == "do_not_ask":
111                  self.fields.pop(key, None)
112              elif field := self.fields.get(key):
113                  field.required = visibility == "required"
114                  field.widget.is_required = field.required
115                  min_value = self.event.cfp.fields.get(key, {}).get("min_length")
116                  max_value = self.event.cfp.fields.get(key, {}).get("max_length")
117                  if min_value or max_value:
118                      if min_value:
119                          field.widget.attrs["data-minlength"] = min_value
120                      if max_value:
121                          field.widget.attrs["data-maxlength"] = max_value
122                      field.widget.attrs["data-count-in"] = count_in
123                      field.validators.append(
124                          partial(
125                              self.validate_field_length,
126                              min_length=min_value,
127                              max_length=max_value,
128                              count_in=count_in,
129                          )
130                      )
131                      field.original_help_text = getattr(field, "original_help_text", "")
132                      field.added_help_text = self.get_help_text(
133                          "", min_value, max_value, count_in
134                      )
135                      field.help_text = (
136                          field.original_help_text + " " + field.added_help_text
137                      )
138          if field := self.fields.get("tags"):
139              min_number, max_number = self.event.cfp.tag_limits
140              field.original_help_text = getattr(
141                  field, "original_help_text", field.help_text or ""
142              )
143              if min_number or max_number:
144                  field.validators.append(
145                      partial(
146                          self.validate_tag_count,
147                          min_number=min_number,
148                          max_number=max_number,
149                      )
150                  )
151                  field.added_help_text = self.get_tag_help_text(
152                      "", min_number, max_number
153                  )
154                  field.help_text = (
155                      field.original_help_text + " " + field.added_help_text
156                  ).strip()
157              elif field.original_help_text:
158                  field.help_text = field.original_help_text
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L104–105: super().__init__(*args, **kwa… … count_in = self.event.cfp.set…"]
  B2{"L106: for key in self.Meta.request_require"}
  B3{"L107–110: if visibility == 'do_not_ask'"}
  B4["L111: self.fields.pop(key, None)"]
  B5{"L112: if (field := self.fields.get(key))"}
  B6{"L113–117: if min_value or max_value"}
  B7{"L118: if min_value"}
  B8["L119: field.widget.attrs[#quot;data-minlength#quot;] = min_value"]
  B9{"L120: if max_value"}
  B10["L121: field.widget.attrs[#quot;data-maxlength#quot;] = max_value"]
  B11["L122–135: field.widget.attrs[#quot;data… … field.help_text = ("]
  B12{"L138: if (field := self.fields.get('tags'))"}
  B13{"L139–143: if min_number or max_number"}
  B14["L144–154: field.validators.append( … field.help_text = ("]
  B15{"L157: if field.original_help_text"}
  B16["L158: field.help_text = field.original_help_text"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B12
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B2
  B5 -- Sai --> B2
  B5 -- Đúng --> B6
  B6 -- Sai --> B2
  B6 -- Đúng --> B7
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B9
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> B11
  B11 --> B2
  B12 -- Đúng --> B13
  B12 -- Sai --> EXIT
  B13 -- Đúng --> B14
  B13 -- Sai --> B15
  B14 --> EXIT
  B15 -- Đúng --> B16
  B15 -- Sai --> EXIT
  B16 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L106→L107 (lặp) | U061-WB-01, U061-WB-02 |
| 2 | L106→L138 (thoát vòng lặp) | U061-WB-01, U061-WB-02 |
| 3 | L110→L111 (Đúng) | U061-WB-02 |
| 4 | L110→L112 (Sai) | U061-WB-01, U061-WB-02 |
| 5 | L112→L106 (Sai) | U061-WB-01, U061-WB-02 |
| 6 | L112→L113 (Đúng) | U061-WB-01, U061-WB-02 |
| 7 | L117→L106 (Sai) | U061-WB-01 |
| 8 | L117→L118 (Đúng) | U061-WB-01, U061-WB-02 |
| 9 | L118→L119 (Đúng) | U061-WB-02 |
| 10 | L118→L120 (Sai) | U061-WB-01 |
| 11 | L120→L121 (Đúng) | U061-WB-01, U061-WB-02 |
| 12 | L120→L122 (Sai) | U061-WB-02 |
| 13 | L138→L139 (Đúng) | U061-WB-01, U061-WB-02 |
| 14 | L138→thoát hàm (Sai) | U061-WB-01 |
| 15 | L143→L144 (Đúng) | U061-WB-02 |
| 16 | L143→L157 (Sai) | U061-WB-01 |
| 17 | L157→L158 (Đúng) | U061-WB-01 |
| 18 | L157→thoát hàm (Sai) | U061-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U061-WB-01 | Kịch bản dựng trong test: request require init handles max only no limits and no tags field | assert "data-minlength" not in form_no_tags.fields["abstract"].widget.attrs; assert form_no_tags.fields["abstract"].widget.attrs["data-maxlength"] == 100; assert form_with_tags.fields["tags"].help_text == "Existing tag help"; … (+1 assert) | L106→L107 (lặp); L106→L138 (thoát vòng lặp); L110→L112 (Sai); L112→L106 (Sai); L112→L113 (Đúng); L117→L106 (Sai); L117→L118 (Đúng); L118→L120 (Sai); L120→L121 (Đúng); L138→L139 (Đúng); L138→thoát hàm (Sai); L143→L157 (Sai); L157→L158 (Đúng); L157→thoát hàm (Sai) | Pass |
| U061-WB-02 | Kịch bản dựng trong test: request require init configures visibility lengths and tags | assert "notes" not in form.fields; assert form.fields["title"].required is True; assert form.fields["title"].widget.is_required is True; … (+9 assert) | L106→L107 (lặp); L106→L138 (thoát vòng lặp); L110→L111 (Đúng); L110→L112 (Sai); L112→L106 (Sai); L112→L113 (Đúng); L117→L118 (Đúng); L118→L119 (Đúng); L120→L121 (Đúng); L120→L122 (Sai); L138→L139 (Đúng); L143→L144 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U061-WB-01: `Unit/bo_test_c2/test_U061_RequestRequire___init.py::test_request_require_init_handles_max_only_no_limits_and_no_tags_field`
- U061-WB-02: `Unit/bo_test_c2/test_U061_RequestRequire___init.py::test_request_require_init_configures_visibility_lengths_and_tags`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
