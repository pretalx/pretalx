# U010 · `change_row`

**Đã phủ đủ C2: 24/24 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/templatetags/history.py`](../../../../src/pretalx/common/templatetags/history.py) dòng 64–141 |
| Độ phức tạp Radon (CC) | 25 |
| CFG | N = 29 nút, E = 39 cạnh |
| V(G) = số quyết định + 1 | 12 + 1 = 13 (đồ thị có P = 2 thành phần rời: E − N + 2P = 14) |
| Nhánh C2 | 24/24 |
| Số test case | 7 |
| File test | [`test_common_tt_history_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_tt_history_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 63  @register.inclusion_tag("common/change_row.html", takes_context=True)
 64  def change_row(context, field, change, log):
 65      from pretalx.common.text.diff import preformat_diff, render_diff  # noqa: PLC0415 -- slow import
 66  
 67      event = context.get("request").event
 68      locale = event.locale if event else get_language()
 69      question = change.get("question")
 70      old_value = change.get("old")
 71      new_value = change.get("new")
 72      field_obj = change.get("field")
 73      form_field = change.get("form_field")
 74      label = question.question if question else change.get("label")
 75      if not label:
 76          label = field
 77      if not question:
 78          label = capfirst(label)
 79  
 80      result = {
 81          "label": label,
 82          "old": old_value,
 83          "new": new_value,
 84          "question": change.get("question"),
 85      }
 86  
 87      if "old_display" in change or "new_display" in change:
 88          result["old"] = change.get("old_display", old_value)
 89          result["new"] = change.get("new_display", new_value)
 90      elif (field_obj and isinstance(field_obj, models.BooleanField)) or isinstance(
 91          form_field, forms.BooleanField
 92      ):
 93          result["old"] = render_boolean(old_value)
 94          result["new"] = render_boolean(new_value)
 95      elif choices := (change.get("choices") or form_field_choices(form_field)):
 96          result["old"] = resolve_choices(choices, old_value)
 97          result["new"] = resolve_choices(choices, new_value)
 98      elif isinstance(old_value, (list, tuple)) or isinstance(new_value, (list, tuple)):
 99          result["old"] = render_list(old_value)
100          result["new"] = render_list(new_value)
101      elif getattr(log.content_object, f"get_{field}_display", None):
102          result["old"] = get_display(log.content_object, field, old_value)
103          result["new"] = get_display(log.content_object, field, new_value)
104      elif isinstance(old_value, dict) or isinstance(new_value, dict):
105          if not isinstance(old_value, dict):
106              lang = next(iter(new_value)) if len(new_value) == 1 else locale
107              old_value = {lang: old_value or ""}
108          if not isinstance(new_value, dict):
109              lang = next(iter(old_value)) if len(old_value) == 1 else locale
110              new_value = {lang: new_value or ""}
111  
112          languages = set(old_value.keys()) | set(new_value.keys())
113          rows = []
114          for lang in languages:
115              lang_old = old_value.get(lang)
116              lang_new = new_value.get(lang)
117              diff_data = render_diff(lang_old, lang_new)
118              rows.append(
119                  {
120                      "label": None,
121                      "old": lang_old,
122                      "new": lang_new,
123                      "language": lang,
124                      "question": change.get("question"),
125                      "diff_data": diff_data,
126                  }
127              )
128          rows[0]["label"] = label
129          rows[0]["rowspan"] = len(languages)
130          return {"rows": rows, "field": field}
131      else:
132          result["preformatted"] = isinstance(field_obj, models.FileField)
133          result["diff_data"] = render_diff(
134              old_value, new_value, markdown=not result["preformatted"]
135          )
136          if result["preformatted"]:
137              result["diff_data"] = preformat_diff(
138                  result["diff_data"], old_value, new_value
139              )
140  
141      return {"rows": [result], "field": field}
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L65: from pretalx.common.text.diff import preformat_diff, render…"]
  B2{"L67–75: if not label"}
  B3["L76: label = field"]
  B4{"L77: if not question"}
  B5["L78: label = capfirst(label)"]
  B6{"L80–87: if 'old_display' in change or 'new_display' in change"}
  B7["L88–89: result[#quot;old#quot;] = cha… … result[#quot;new#quot;] = cha…"]
  B8{"L90: if field_obj and isinstance(field_obj, models.BooleanField)…"}
  B9["L93–94: result[#quot;old#quot;] = ren… … result[#quot;new#quot;] = ren…"]
  B10{"L95: if (choices := (change.get('choices') or form_field_choices…"}
  B11["L96–97: result[#quot;old#quot;] = res… … result[#quot;new#quot;] = res…"]
  B12{"L98: if isinstance(old_value, (list, tuple)) or isinstance(new_v…"}
  B13["L99–100: result[#quot;old#quot;] = ren… … result[#quot;new#quot;] = ren…"]
  B14{"L101: if getattr(log.content_object, f'get_{field}_display', None)"}
  B15["L102–103: result[#quot;old#quot;] = get… … result[#quot;new#quot;] = get…"]
  B16{"L104: if isinstance(old_value, dict) or isinstance(new_value, dic…"}
  B17{"L105: if not isinstance(old_value, dict)"}
  B18["L106–107: lang = next(iter(new_value)) … … old_value = {lang: old_value …"]
  B19{"L108: if not isinstance(new_value, dict)"}
  B20["L109–110: lang = next(iter(old_value)) … … new_value = {lang: new_value …"]
  B21["L112–113: languages = set(old_value.key… … rows = []"]
  B22{"L114: for lang in languages"}
  B23["L115–118: lang_old = old_value.get(lang) … rows.append("]
  B24["L128–130: rows[0][#quot;label#quot;] = … … return {#quot;rows#quot;: row…"]
  B25{"L132–136: if result['preformatted']"}
  B26["L137: result[#quot;diff_data#quot;] = preformat_diff("]
  B27["L141: return {#quot;rows#quot;: [result], #quot;field#quot;: field}"]
  EXIT(["Kết thúc"])
  START --> B1
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> B4
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> B6
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> B27
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B27
  B10 -- Đúng --> B11
  B10 -- Sai --> B12
  B11 --> B27
  B12 -- Đúng --> B13
  B12 -- Sai --> B14
  B13 --> B27
  B14 -- Đúng --> B15
  B14 -- Sai --> B16
  B15 --> B27
  B16 -- Đúng --> B17
  B16 -- Sai --> B25
  B17 -- Đúng --> B18
  B17 -- Sai --> B19
  B18 --> B19
  B19 -- Đúng --> B20
  B19 -- Sai --> B21
  B20 --> B21
  B21 --> B22
  B22 -- lặp --> B23
  B22 -- thoát vòng lặp --> B24
  B23 --> B22
  B24 --> EXIT
  B25 -- Đúng --> B26
  B25 -- Sai --> B27
  B26 --> B27
  B27 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L75→L76 (Đúng) | U010-WB-01, U010-WB-03, U010-WB-02, U010-WB-04, U010-WB-07, U010-WB-05, U010-WB-06 |
| 2 | L75→L77 (Sai) | U010-WB-03, U010-WB-05 |
| 3 | L77→L78 (Đúng) | U010-WB-01, U010-WB-03, U010-WB-02, U010-WB-04, U010-WB-07, U010-WB-05, U010-WB-06 |
| 4 | L77→L80 (Sai) | U010-WB-03 |
| 5 | L87→L88 (Đúng) | U010-WB-03 |
| 6 | L87→L90 (Sai) | U010-WB-01, U010-WB-02, U010-WB-04, U010-WB-07, U010-WB-05, U010-WB-06 |
| 7 | L90→L93 (Đúng) | U010-WB-04 |
| 8 | L90→L95 (Sai) | U010-WB-01, U010-WB-02, U010-WB-07, U010-WB-05, U010-WB-06 |
| 9 | L95→L96 (Đúng) | U010-WB-05 |
| 10 | L95→L98 (Sai) | U010-WB-01, U010-WB-02, U010-WB-07, U010-WB-06 |
| 11 | L98→L101 (Sai) | U010-WB-01, U010-WB-02, U010-WB-07 |
| 12 | L98→L99 (Đúng) | U010-WB-06 |
| 13 | L101→L102 (Đúng) | U010-WB-07 |
| 14 | L101→L104 (Sai) | U010-WB-01, U010-WB-02 |
| 15 | L104→L105 (Đúng) | U010-WB-01 |
| 16 | L104→L132 (Sai) | U010-WB-02 |
| 17 | L105→L106 (Đúng) | U010-WB-01 |
| 18 | L105→L108 (Sai) | U010-WB-01 |
| 19 | L108→L109 (Đúng) | U010-WB-01 |
| 20 | L108→L112 (Sai) | U010-WB-01 |
| 21 | L114→L115 (lặp) | U010-WB-01 |
| 22 | L114→L128 (thoát vòng lặp) | U010-WB-01 |
| 23 | L136→L137 (Đúng) | U010-WB-02 |
| 24 | L136→L141 (Sai) | U010-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U010-WB-01 | Kịch bản dựng trong test: localized dict diffs | assert len(res_single["rows"]) == 1; assert res_single["rows"][0]["language"] == "en"; assert res_single["rows"][0]["old"] == "Hello"; … (+5 assert) | L75→L76 (Đúng); L77→L78 (Đúng); L87→L90 (Sai); L90→L95 (Sai); L95→L98 (Sai); L98→L101 (Sai); L101→L104 (Sai); L104→L105 (Đúng); L105→L106 (Đúng); L105→L108 (Sai); L108→L109 (Đúng); L108→L112 (Sai); L114→L115 (lặp); L114→L128 (thoát vòng lặp) | Pass |
| U010-WB-02 | Kịch bản dựng trong test: default and file field diffs | assert res_text["rows"][0]["preformatted"] is False; assert res_text["rows"][0]["diff_data"] is not None; assert res_file["rows"][0]["preformatted"] is True; … (+1 assert) | L75→L76 (Đúng); L77→L78 (Đúng); L87→L90 (Sai); L90→L95 (Sai); L95→L98 (Sai); L98→L101 (Sai); L101→L104 (Sai); L104→L132 (Sai); L136→L137 (Đúng); L136→L141 (Sai) | Pass |
| U010-WB-03 | Kịch bản dựng trong test: label resolution and explicit display | assert res_question["rows"][0]["label"] == "favorite color?"; assert res_question["rows"][0]["old"] == "Red"; assert res_question["rows"][0]["new"] == "b"; … (+3 assert) | L75→L76 (Đúng); L75→L77 (Sai); L77→L78 (Đúng); L77→L80 (Sai); L87→L88 (Đúng) | Pass |
| U010-WB-04 | change={'field': <django.db.models.fields.BooleanField>, 'old': True, 'new': False} | assert row["old"] == expected_old; assert row["new"] == expected_new | L75→L76 (Đúng); L77→L78 (Đúng); L87→L90 (Sai); L90→L93 (Đúng) | Pass |
| U010-WB-05 | Kịch bản dựng trong test: choices from change and form field | assert res_dict["rows"][0]["old"] == "Alpha"; assert res_dict["rows"][0]["new"] == "Beta"; assert res_form["rows"][0]["old"] == "One"; … (+1 assert) | L75→L76 (Đúng); L75→L77 (Sai); L77→L78 (Đúng); L87→L90 (Sai); L90→L95 (Sai); L95→L96 (Đúng) | Pass |
| U010-WB-06 | Kịch bản dựng trong test: list and tuple values | assert res["rows"][0]["old"] == "a, b"; assert res["rows"][0]["new"] == "c" | L75→L76 (Đúng); L77→L78 (Đúng); L87→L90 (Sai); L90→L95 (Sai); L95→L98 (Sai); L98→L99 (Đúng) | Pass |
| U010-WB-07 | Kịch bản dựng trong test: model get display | assert res["rows"][0]["old"] == "Display:draft"; assert res["rows"][0]["new"] == "Display:live" | L75→L76 (Đúng); L77→L78 (Đúng); L87→L90 (Sai); L90→L95 (Sai); L95→L98 (Sai); L98→L101 (Sai); L101→L102 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U010-WB-01: `Unit/whitebox/test_common_tt_history_units.py::test_change_row_localized_dict_diffs`
- U010-WB-02: `Unit/whitebox/test_common_tt_history_units.py::test_change_row_default_and_file_field_diffs`
- U010-WB-03: `Unit/whitebox/test_common_tt_history_units.py::test_change_row_label_resolution_and_explicit_display`
- U010-WB-04: `Unit/whitebox/test_common_tt_history_units.py::test_change_row_boolean_fields[change0]`
- U010-WB-05: `Unit/whitebox/test_common_tt_history_units.py::test_change_row_choices_from_change_and_form_field`
- U010-WB-06: `Unit/whitebox/test_common_tt_history_units.py::test_change_row_list_and_tuple_values`
- U010-WB-07: `Unit/whitebox/test_common_tt_history_units.py::test_change_row_model_get_display`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
