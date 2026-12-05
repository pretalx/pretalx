# U042 · `CfPEditorMixin._build_field_data`

**Đã phủ đủ C2: 14/14 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/cfp.py`](../../../../src/pretalx/orga/views/cfp.py) dòng 975–1026 |
| Độ phức tạp Radon (CC) | 16 |
| CFG | N = 16 nút, E = 22 cạnh |
| V(G) = số quyết định + 1 | 7 + 1 = 8 (= E − N + 2 = 22 − 16 + 2) |
| Nhánh C2 | 14/14 |
| Số test case | 3 |
| File test | [`test_U042_CfPEditorMixin__build_field_data.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U042_CfPEditorMixin__build_field_data.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 975      def _build_field_data(self, key, fields_config, step, form, auto_required):
 976          auto_hidden_reason = self.auto_hidden.get(key)
 977          is_auto_required = key in auto_required
 978  
 979          cfp = self.request.event.cfp
 980          field_settings = cfp.fields.get(key, default_fields().get(key, {}))
 981          visibility = field_settings.get("visibility", "do_not_ask")
 982  
 983          if is_auto_required:
 984              visibility = "required"
 985          elif visibility == "do_not_ask" and not auto_hidden_reason:
 986              return None
 987  
 988          custom_config = next((f for f in fields_config if f.get("key") == key), {})
 989          custom_label = custom_config.get("label") or ""
 990          custom_help_text = custom_config.get("help_text") or ""
 991  
 992          if isinstance(custom_label, dict):
 993              custom_label = LazyI18nString(custom_label)
 994          if isinstance(custom_help_text, dict):
 995              custom_help_text = LazyI18nString(custom_help_text)
 996  
 997          label = (
 998              custom_label
 999              if has_i18n_content(custom_label)
1000              else get_field_label(key, step.label_model)
1001          )
1002  
1003          form_field = None
1004          if form and key in form.fields:
1005              form_field = form[key]
1006              if has_i18n_content(custom_label):
1007                  form_field.label = custom_label
1008              if has_i18n_content(custom_help_text):
1009                  form_field.help_text = rich_text(str(custom_help_text))
1010  
1011          return {
1012              "key": key,
1013              "label": label,
1014              "help_text": custom_help_text,
1015              "required": None
1016              if visibility == "do_not_ask"
1017              else visibility == "required",
1018              "min_length": field_settings.get("min_length"),
1019              "max_length": field_settings.get("max_length"),
1020              "max": field_settings.get("max"),
1021              "is_question": False,
1022              "form_field": form_field,
1023              "default_value": getattr(form, "default_values", {}).get(key),
1024              "auto_hidden_reason": auto_hidden_reason,
1025              "is_auto_required": is_auto_required,
1026          }
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L976–983: if is_auto_required"}
  B2["L984: visibility = #quot;required#quot;"]
  B3{"L985: if visibility == 'do_not_ask' and (not auto_hidden_reason)"}
  B4["L986: return None"]
  B5{"L988–992: if isinstance(custom_label, dict)"}
  B6["L993: custom_label = LazyI18nString(custom_label)"]
  B7{"L994: if isinstance(custom_help_text, dict)"}
  B8["L995: custom_help_text = LazyI18nString(custom_help_text)"]
  B9{"L997–1004: if form and key in form.fields"}
  B10{"L1005–1006: if has_i18n_content(custom_label)"}
  B11["L1007: form_field.label = custom_label"]
  B12{"L1008: if has_i18n_content(custom_help_text)"}
  B13["L1009: form_field.help_text = rich_text(str(custom_help_text))"]
  B14["L1011: return {"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B5
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B7
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B9
  B9 -- Đúng --> B10
  B9 -- Sai --> B14
  B10 -- Đúng --> B11
  B10 -- Sai --> B12
  B11 --> B12
  B12 -- Đúng --> B13
  B12 -- Sai --> B14
  B13 --> B14
  B14 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L983→L984 (Đúng) | U042-WB-02 |
| 2 | L983→L985 (Sai) | U042-WB-01, U042-WB-03 |
| 3 | L985→L986 (Đúng) | U042-WB-03 |
| 4 | L985→L988 (Sai) | U042-WB-01 |
| 5 | L992→L993 (Đúng) | U042-WB-02 |
| 6 | L992→L994 (Sai) | U042-WB-01 |
| 7 | L994→L995 (Đúng) | U042-WB-02 |
| 8 | L994→L997 (Sai) | U042-WB-01 |
| 9 | L1004→L1005 (Đúng) | U042-WB-01, U042-WB-02 |
| 10 | L1004→L1011 (Sai) | U042-WB-01 |
| 11 | L1006→L1007 (Đúng) | U042-WB-02 |
| 12 | L1006→L1008 (Sai) | U042-WB-01 |
| 13 | L1008→L1009 (Đúng) | U042-WB-02 |
| 14 | L1008→L1011 (Sai) | U042-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U042-WB-01 | Kịch bản dựng trong test: cfp editor mixin build field data auto hidden and plain form | assert data["required"] is None; assert data["label"] == "Fallback Label"; assert data["auto_hidden_reason"] == "Hidden reason"; … (+3 assert) | L983→L985 (Sai); L985→L988 (Sai); L992→L994 (Sai); L994→L997 (Sai); L1004→L1005 (Đúng); L1004→L1011 (Sai); L1006→L1008 (Sai); L1008→L1011 (Sai) | Pass |
| U042-WB-02 | Kịch bản dựng trong test: cfp editor mixin build field data auto required and dict labels | assert data["required"] is True; assert data["is_auto_required"] is True; assert data["default_value"] == "def"; … (+2 assert) | L983→L984 (Đúng); L992→L993 (Đúng); L994→L995 (Đúng); L1004→L1005 (Đúng); L1006→L1007 (Đúng); L1008→L1009 (Đúng) | Pass |
| U042-WB-03 | Kịch bản dựng trong test: cfp editor mixin build field data hidden returns none | assert mixin._build_field_data("title", [], step, None, set()) is None | L983→L985 (Sai); L985→L986 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U042-WB-01: `Unit/bo_test_c2/test_U042_CfPEditorMixin__build_field_data.py::test_cfp_editor_mixin_build_field_data_auto_hidden_and_plain_form`
- U042-WB-02: `Unit/bo_test_c2/test_U042_CfPEditorMixin__build_field_data.py::test_cfp_editor_mixin_build_field_data_auto_required_and_dict_labels`
- U042-WB-03: `Unit/bo_test_c2/test_U042_CfPEditorMixin__build_field_data.py::test_cfp_editor_mixin_build_field_data_hidden_returns_none`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
