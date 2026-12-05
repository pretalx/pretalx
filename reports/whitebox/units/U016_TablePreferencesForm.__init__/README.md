# U016 · `TablePreferencesForm.__init__`

**Đã phủ đủ C2: 14/14 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/forms/tables.py`](../../../../src/pretalx/common/forms/tables.py) dòng 25–90 |
| Độ phức tạp Radon (CC) | 21 |
| CFG | N = 19 nút, E = 25 cạnh |
| V(G) = số quyết định + 1 | 7 + 1 = 8 (= E − N + 2 = 25 − 19 + 2) |
| Nhánh C2 | 14/14 |
| Số test case | 3 |
| File test | [`test_U016_TablePreferencesForm___init.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U016_TablePreferencesForm___init.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
25      def __init__(
26          self, *args, table=None, export=False, selected=None, ordering=None, **kwargs
27      ):
28          if not table:
29              raise ValueError("No table provided to TablePreferencesForm")
30  
31          super().__init__(*args, **kwargs)
32  
33          self.table = table
34          self.export = export
35          self.shown_columns = []
36          self.hidden_columns = []
37          self.sort_choices = []
38          numeric = {}
39  
40          canonical = {
41              name: order for order, name in enumerate(table.canonical_column_names)
42          }
43  
44          for name, column in table.columns.items():
45              if not self._is_configurable(name, column):
46                  continue
47              entry = {
48                  "name": name,
49                  "label": str(column.verbose_name),
50                  "order": canonical[name],
51              }
52              shown = name in selected if selected is not None else column.visible
53              if shown:
54                  self.shown_columns.append(entry)
55              else:
56                  self.hidden_columns.append(entry)
57              if column.orderable:
58                  numeric[name] = is_numeric_column(column)
59                  self.sort_choices.append({**entry, "numeric": numeric[name]})
60  
61          if selected is not None:
62              position = {name: index for index, name in enumerate(selected)}
63              self.shown_columns.sort(key=lambda column: position[column["name"]])
64          self.hidden_columns.sort(key=lambda column: column["order"])
65          self.sort_choices.sort(key=lambda choice: choice["label"])
66          if ordering is None:
67              levels = table.current_ordering
68          else:
69              levels = [
70                  {
71                      "column": field.removeprefix("-"),
72                      "direction": "desc" if field.startswith("-") else "asc",
73                  }
74                  for field in ordering
75              ]
76          self.sort_levels = [
77              {**level, "numeric": numeric[level["column"]]}
78              for level in levels
79              if level["column"] in numeric
80          ][:MAX_SORT_LEVELS]
81  
82          known = {
83              column["name"] for column in (*self.shown_columns, *self.hidden_columns)
84          }
85          defaults = (
86              getattr(table, "default_columns", None)
87              or getattr(getattr(table, "Meta", None), "fields", None)
88              or [column["name"] for column in self.shown_columns]
89          )
90          self.default_columns = [name for name in defaults if name in known]
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L28: if not table"}
  B2["L29: raise ValueError(#quot;No table provided to TablePreferencesForm…"]
  B3["L31–40: super().__init__(*args, **kwa… … canonical = {"]
  B4{"L44: for (name, column) in table.columns.items()"}
  B5{"L45: if not self._is_configurable(name, column)"}
  B6["L46: continue"]
  B7{"L47–53: if shown"}
  B8["L54: self.shown_columns.append(entry)"]
  B9["L56: self.hidden_columns.append(entry)"]
  B10{"L57: if column.orderable"}
  B11["L58–59: numeric[name] = is_numeric_co… … self.sort_choices.append({**e…"]
  B12{"L61: if selected is not None"}
  B13["L62–63: position = {name: index for i… … self.shown_columns.sort(key=l…"]
  B14{"L64–66: if ordering is None"}
  B15["L67: levels = table.current_ordering"]
  B16["L69: levels = ["]
  B17["L76–90: self.sort_levels = [ … self.default_columns = [name …"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> B4
  B4 -- lặp --> B5
  B4 -- thoát vòng lặp --> B12
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B4
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B10
  B9 --> B10
  B10 -- Sai --> B4
  B10 -- Đúng --> B11
  B11 --> B4
  B12 -- Đúng --> B13
  B12 -- Sai --> B14
  B13 --> B14
  B14 -- Đúng --> B15
  B14 -- Sai --> B16
  B15 --> B17
  B16 --> B17
  B17 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L28→L29 (Đúng) | U016-WB-03 |
| 2 | L28→L31 (Sai) | U016-WB-01, U016-WB-02 |
| 3 | L44→L45 (lặp) | U016-WB-01, U016-WB-02 |
| 4 | L44→L61 (thoát vòng lặp) | U016-WB-01, U016-WB-02 |
| 5 | L45→L46 (Đúng) | U016-WB-01 |
| 6 | L45→L47 (Sai) | U016-WB-01, U016-WB-02 |
| 7 | L53→L54 (Đúng) | U016-WB-01, U016-WB-02 |
| 8 | L53→L56 (Sai) | U016-WB-01, U016-WB-02 |
| 9 | L57→L44 (Sai) | U016-WB-01, U016-WB-02 |
| 10 | L57→L58 (Đúng) | U016-WB-01, U016-WB-02 |
| 11 | L61→L62 (Đúng) | U016-WB-01 |
| 12 | L61→L64 (Sai) | U016-WB-02 |
| 13 | L66→L67 (Đúng) | U016-WB-02 |
| 14 | L66→L69 (Sai) | U016-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U016-WB-01 | Kịch bản dựng trong test: table preferences form init with selected ordering and meta defaults | assert [c["name"] for c in form.shown_columns] == ["count", "title"]; assert [c["name"] for c in form.hidden_columns] == [ "notes", "c1", "c2", "c3", "c4", ]; assert [c["name"] for c in form.sort_choices] == sorted( ["title", "count", "c1", "c2", "c3", "c4"], key=lambda n: columns[n].verbose_name, … | L28→L31 (Sai); L44→L45 (lặp); L44→L61 (thoát vòng lặp); L45→L46 (Đúng); L45→L47 (Sai); L53→L54 (Đúng); L53→L56 (Sai); L57→L44 (Sai); L57→L58 (Đúng); L61→L62 (Đúng); L66→L69 (Sai) | Pass |
| U016-WB-02 | Kịch bản dựng trong test: table preferences form init without selected or ordering falls back | assert [c["name"] for c in form.shown_columns] == ["title"]; assert [c["name"] for c in form.hidden_columns] == ["hidden_col"]; assert form.sort_levels == [ {"column": "title", "direction": "asc", "numeric": False} ]; … (+1 assert) | L28→L31 (Sai); L44→L45 (lặp); L44→L61 (thoát vòng lặp); L45→L47 (Sai); L53→L54 (Đúng); L53→L56 (Sai); L57→L44 (Sai); L57→L58 (Đúng); L61→L64 (Sai); L66→L67 (Đúng) | Pass |
| U016-WB-03 | Kịch bản dựng trong test: table preferences form requires table | ném ValueError | L28→L29 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U016-WB-01: `Unit/bo_test_c2/test_U016_TablePreferencesForm___init.py::test_table_preferences_form_init_with_selected_ordering_and_meta_defaults`
- U016-WB-02: `Unit/bo_test_c2/test_U016_TablePreferencesForm___init.py::test_table_preferences_form_init_without_selected_or_ordering_falls_back`
- U016-WB-03: `Unit/bo_test_c2/test_U016_TablePreferencesForm___init.py::test_table_preferences_form_requires_table`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
