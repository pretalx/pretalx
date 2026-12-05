  25 |     def __init__(
  26 |         self, *args, table=None, export=False, selected=None, ordering=None, **kwargs
  27 |     ):
  28 |         if not table:
  29 |             raise ValueError("No table provided to TablePreferencesForm")
  30 | 
  31 |         super().__init__(*args, **kwargs)
  32 | 
  33 |         self.table = table
  34 |         self.export = export
  35 |         self.shown_columns = []
  36 |         self.hidden_columns = []
  37 |         self.sort_choices = []
  38 |         numeric = {}
  39 | 
  40 |         canonical = {
  41 |             name: order for order, name in enumerate(table.canonical_column_names)
  42 |         }
  43 | 
  44 |         for name, column in table.columns.items():
  45 |             if not self._is_configurable(name, column):
  46 |                 continue
  47 |             entry = {
  48 |                 "name": name,
  49 |                 "label": str(column.verbose_name),
  50 |                 "order": canonical[name],
  51 |             }
  52 |             shown = name in selected if selected is not None else column.visible
  53 |             if shown:
  54 |                 self.shown_columns.append(entry)
  55 |             else:
  56 |                 self.hidden_columns.append(entry)
  57 |             if column.orderable:
  58 |                 numeric[name] = is_numeric_column(column)
  59 |                 self.sort_choices.append({**entry, "numeric": numeric[name]})
  60 | 
  61 |         if selected is not None:
  62 |             position = {name: index for index, name in enumerate(selected)}
  63 |             self.shown_columns.sort(key=lambda column: position[column["name"]])
  64 |         self.hidden_columns.sort(key=lambda column: column["order"])
  65 |         self.sort_choices.sort(key=lambda choice: choice["label"])
  66 |         if ordering is None:
  67 |             levels = table.current_ordering
  68 |         else:
  69 |             levels = [
  70 |                 {
  71 |                     "column": field.removeprefix("-"),
  72 |                     "direction": "desc" if field.startswith("-") else "asc",
  73 |                 }
  74 |                 for field in ordering
  75 |             ]
  76 |         self.sort_levels = [
  77 |             {**level, "numeric": numeric[level["column"]]}
  78 |             for level in levels
  79 |             if level["column"] in numeric
  80 |         ][:MAX_SORT_LEVELS]
  81 | 
  82 |         known = {
  83 |             column["name"] for column in (*self.shown_columns, *self.hidden_columns)
  84 |         }
  85 |         defaults = (
  86 |             getattr(table, "default_columns", None)
  87 |             or getattr(getattr(table, "Meta", None), "fields", None)
  88 |             or [column["name"] for column in self.shown_columns]
  89 |         )
  90 |         self.default_columns = [name for name in defaults if name in known]
