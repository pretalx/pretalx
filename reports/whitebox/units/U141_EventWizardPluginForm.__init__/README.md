# U141 · `EventWizardPluginForm.__init__`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/event/interfaces/forms/event.py`](../../../../src/pretalx/event/interfaces/forms/event.py) dòng 701–735 |
| Độ phức tạp Radon (CC) | 8 |
| CFG | N = 10 nút, E = 12 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 12 − 10 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 1 |
| File test | [`test_U141_EventWizardPluginForm___init.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U141_EventWizardPluginForm___init.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
701      def __init__(
702          self,
703          *args,
704          user=None,
705          locales=None,
706          locale=None,
707          timezone=None,
708          organiser=None,
709          copy_from_event=None,
710          **kwargs,
711      ):
712          super().__init__(*args, **kwargs)
713          self.grouped_plugins = get_all_plugins_grouped()
714          all_plugins = []
715          choices = []
716          for (_category_key, category_label), plugins in self.grouped_plugins.items():
717              all_plugins.extend(plugins)
718              choices.append(
719                  (category_label, [(plugin.module, plugin.name) for plugin in plugins])
720              )
721          if not all_plugins:
722              return
723          initial_plugins = []
724          if copy_from_event:
725              available_modules = {p.module for p in all_plugins}
726              initial_plugins = [
727                  p for p in copy_from_event.plugin_list if p in available_modules
728              ]
729          self.fields["plugins"] = forms.MultipleChoiceField(
730              label=_("Plugins"),
731              required=False,
732              choices=choices,
733              initial=initial_plugins,
734              widget=PluginSelectWidget(plugins=all_plugins),
735          )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L712–715: super().__init__(*args, **kwa… … choices = []"]
  B2{"L716: for ((_category_key, category_label), plugins) in self.grou…"}
  B3["L717–718: all_plugins.extend(plugins) … choices.append("]
  B4{"L721: if not all_plugins"}
  B5["L722: return"]
  B6{"L723–724: if copy_from_event"}
  B7["L725–726: available_modules = {p.module… … initial_plugins = ["]
  B8["L729: self.fields[#quot;plugins#quot;] = forms.MultipleChoiceField("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B4
  B3 --> B2
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> EXIT
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> B8
  B8 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L716→L717 (lặp) | U141-WB-01 |
| 2 | L716→L721 (thoát vòng lặp) | U141-WB-01 |
| 3 | L721→L722 (Đúng) | U141-WB-01 |
| 4 | L721→L723 (Sai) | U141-WB-01 |
| 5 | L724→L725 (Đúng) | U141-WB-01 |
| 6 | L724→L729 (Sai) | U141-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U141-WB-01 | Kịch bản dựng trong test: event wizard plugin form init handles empty and copied plugins | assert "plugins" not in empty_form.fields; assert plain_form.fields["plugins"].initial == []; assert copied_form.fields["plugins"].initial == ["plugin.two"] | L716→L717 (lặp); L716→L721 (thoát vòng lặp); L721→L722 (Đúng); L721→L723 (Sai); L724→L725 (Đúng); L724→L729 (Sai) | Pass |

Test tương ứng (pytest node id):

- U141-WB-01: `Unit/bo_test_c2/test_U141_EventWizardPluginForm___init.py::test_event_wizard_plugin_form_init_handles_empty_and_copied_plugins`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
