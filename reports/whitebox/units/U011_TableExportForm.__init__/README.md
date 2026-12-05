# U011 · `TableExportForm.__init__`

**Đã phủ đủ C2: 14/14 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/forms/exports.py`](../../../../src/pretalx/common/forms/exports.py) dòng 27–105 |
| Độ phức tạp Radon (CC) | 24 |
| CFG | N = 17 nút, E = 23 cạnh |
| V(G) = số quyết định + 1 | 7 + 1 = 8 (= E − N + 2 = 23 − 17 + 2) |
| Nhánh C2 | 14/14 |
| Số test case | 2 |
| File test | [`test_U011_TableExportForm___init.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U011_TableExportForm___init.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 27      def __init__(
 28          self,
 29          *args,
 30          event,
 31          user,
 32          table_class,
 33          table=None,
 34          require_name=False,
 35          can_save=False,
 36          form_id="",
 37          **kwargs,
 38      ):
 39          self.event = event
 40          self.user = user
 41          self.table_class = table_class
 42          super().__init__(*args, **kwargs)
 43          if not require_name and can_save:
 44              self.fields["save"] = forms.BooleanField(
 45                  label=_("Save export"),
 46                  required=False,
 47                  help_text=_(
 48                      "You can re-run a saved export to download current data in the same format."
 49                  ),
 50              )
 51          saving = "save" in self.fields and (
 52              self.is_bound
 53              and self.fields["save"].widget.value_from_datadict(
 54                  self.data, self.files, self.add_prefix("save")
 55              )
 56          )
 57          self.fields["name"].required = require_name or not self.is_bound or saving
 58          self.serializers = get_table_serializers(event)
 59          self.fields["serializer"] = forms.ChoiceField(
 60              label=_("Export format"),
 61              choices=[
 62                  (identifier, serializer.verbose_name)
 63                  for identifier, serializer in self.serializers.items()
 64              ],
 65              widget=SegmentedRadioSelect,
 66              initial=self.instance.serializer or "csv",
 67          )
 68          posted_serializer = self.fields["serializer"].widget.value_from_datadict(
 69              self.data, self.files, self.add_prefix("serializer")
 70          )
 71          self.option_field_names = []
 72          options = self.instance.serializer_options or {}
 73          for serializer in self.serializers.values():
 74              for name, field in serializer.option_fields(event).items():
 75                  saved = options.get(name)
 76                  if saved is not None and (
 77                      not isinstance(field, forms.ChoiceField) or field.valid_value(saved)
 78                  ):
 79                      field.initial = saved
 80                  if self.is_bound and serializer.identifier != posted_serializer:
 81                      field.required = False
 82                  field_name = f"{serializer.identifier}_{name}"
 83                  self.fields[field_name] = field
 84                  self.option_field_names.append((serializer.identifier, field_name))
 85  
 86          self.live_table = table is not None
 87          self.table = table or self._build_table()
 88          self.from_list_url = self.is_bound and "filters" in self.data
 89          self.fresh_config = not self.is_bound and not self.instance.pk
 90          self.filter_data = self._get_filter_data()
 91          # The toolbar dialog renders no filter widgets, so an unbound form
 92          # for a live table skips building the (query-heavy) filterset.
 93          self.filterset = None
 94          if table is None or self.is_bound:
 95              self.filterset = build_filterset(
 96                  table_class, event, user, {}, form_id=form_id
 97              )
 98          if self.filterset:
 99              self.filterset.data = self.filter_data
100              self.filterset.apply_initials = self.from_list_url or self.fresh_config
101          self.columns = self._get_columns()
102          self.ordering = self._get_ordering()
103          self.columns_form = TablePreferencesForm(
104              table=self.table, export=True, selected=self.columns, ordering=self.ordering
105          )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L39–43: if not require_name and can_save"}
  B2["L44: self.fields[#quot;save#quot;] = forms.BooleanField("]
  B3["L51–72: saving = #quot;save#quot; in … … options = self.instance.seria…"]
  B4{"L73: for serializer in self.serializers.values()"}
  B5{"L74: for (name, field) in serializer.option_fields(event).items()"}
  B6{"L75–76: if saved is not None and (not isinstance(field, forms.Choic…"}
  B7["L79: field.initial = saved"]
  B8{"L80: if self.is_bound and serializer.identifier != posted_serial…"}
  B9["L81: field.required = False"]
  B10["L82–84: field_name = f#quot;{serializ… … self.option_field_names.appen…"]
  B11{"L86–94: if table is None or self.is_bound"}
  B12["L95: self.filterset = build_filterset("]
  B13{"L98: if self.filterset"}
  B14["L99–100: self.filterset.data = self.fi… … self.filterset.apply_initials…"]
  B15["L101–103: self.columns = self._get_colu… … self.columns_form = TablePref…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 --> B4
  B4 -- lặp --> B5
  B4 -- thoát vòng lặp --> B11
  B5 -- thoát vòng lặp --> B4
  B5 -- lặp --> B6
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> B8
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B10
  B10 --> B5
  B11 -- Đúng --> B12
  B11 -- Sai --> B13
  B12 --> B13
  B13 -- Đúng --> B14
  B13 -- Sai --> B15
  B14 --> B15
  B15 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L43→L44 (Đúng) | U011-WB-02 |
| 2 | L43→L51 (Sai) | U011-WB-01 |
| 3 | L73→L74 (lặp) | U011-WB-02, U011-WB-01 |
| 4 | L73→L86 (thoát vòng lặp) | U011-WB-02, U011-WB-01 |
| 5 | L74→L73 (thoát vòng lặp) | U011-WB-02, U011-WB-01 |
| 6 | L74→L75 (lặp) | U011-WB-02, U011-WB-01 |
| 7 | L76→L79 (Đúng) | U011-WB-02, U011-WB-01 |
| 8 | L76→L80 (Sai) | U011-WB-02, U011-WB-01 |
| 9 | L80→L81 (Đúng) | U011-WB-01 |
| 10 | L80→L82 (Sai) | U011-WB-02, U011-WB-01 |
| 11 | L94→L95 (Đúng) | U011-WB-01 |
| 12 | L94→L98 (Sai) | U011-WB-02 |
| 13 | L98→L101 (Sai) | U011-WB-02 |
| 14 | L98→L99 (Đúng) | U011-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U011-WB-01 | Kịch bản dựng trong test: table export form init bound with built table and filterset | assert "save" not in form.fields; assert form.fields["name"].required is False; assert form.fields["serializer"].initial == "csv"; … (+7 assert) | L43→L51 (Sai); L73→L74 (lặp); L73→L86 (thoát vòng lặp); L74→L73 (thoát vòng lặp); L74→L75 (lặp); L76→L79 (Đúng); L76→L80 (Sai); L80→L81 (Đúng); L80→L82 (Sai); L94→L95 (Đúng); L98→L99 (Đúng) | Pass |
| U011-WB-02 | Kịch bản dựng trong test: table export form init unbound with live table skips filterset | assert "save" in form.fields; assert form.fields["name"].required is True; assert form.fields["csv_header"].initial == "Custom Header"; … (+6 assert) | L43→L44 (Đúng); L73→L74 (lặp); L73→L86 (thoát vòng lặp); L74→L73 (thoát vòng lặp); L74→L75 (lặp); L76→L79 (Đúng); L76→L80 (Sai); L80→L82 (Sai); L94→L98 (Sai); L98→L101 (Sai) | Pass |

Test tương ứng (pytest node id):

- U011-WB-01: `Unit/bo_test_c2/test_U011_TableExportForm___init.py::test_table_export_form_init_bound_with_built_table_and_filterset`
- U011-WB-02: `Unit/bo_test_c2/test_U011_TableExportForm___init.py::test_table_export_form_init_unbound_with_live_table_skips_filterset`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
