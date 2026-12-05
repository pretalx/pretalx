  63 | @register.inclusion_tag("common/change_row.html", takes_context=True)
  64 | def change_row(context, field, change, log):
  65 |     from pretalx.common.text.diff import preformat_diff, render_diff  # noqa: PLC0415 -- slow import
  66 | 
  67 |     event = context.get("request").event
  68 |     locale = event.locale if event else get_language()
  69 |     question = change.get("question")
  70 |     old_value = change.get("old")
  71 |     new_value = change.get("new")
  72 |     field_obj = change.get("field")
  73 |     form_field = change.get("form_field")
  74 |     label = question.question if question else change.get("label")
  75 |     if not label:
  76 |         label = field
  77 |     if not question:
  78 |         label = capfirst(label)
  79 | 
  80 |     result = {
  81 |         "label": label,
  82 |         "old": old_value,
  83 |         "new": new_value,
  84 |         "question": change.get("question"),
  85 |     }
  86 | 
  87 |     if "old_display" in change or "new_display" in change:
  88 |         result["old"] = change.get("old_display", old_value)
  89 |         result["new"] = change.get("new_display", new_value)
  90 |     elif (field_obj and isinstance(field_obj, models.BooleanField)) or isinstance(
  91 |         form_field, forms.BooleanField
  92 |     ):
  93 |         result["old"] = render_boolean(old_value)
  94 |         result["new"] = render_boolean(new_value)
  95 |     elif choices := (change.get("choices") or form_field_choices(form_field)):
  96 |         result["old"] = resolve_choices(choices, old_value)
  97 |         result["new"] = resolve_choices(choices, new_value)
  98 |     elif isinstance(old_value, (list, tuple)) or isinstance(new_value, (list, tuple)):
  99 |         result["old"] = render_list(old_value)
 100 |         result["new"] = render_list(new_value)
 101 |     elif getattr(log.content_object, f"get_{field}_display", None):
 102 |         result["old"] = get_display(log.content_object, field, old_value)
 103 |         result["new"] = get_display(log.content_object, field, new_value)
 104 |     elif isinstance(old_value, dict) or isinstance(new_value, dict):
 105 |         if not isinstance(old_value, dict):
 106 |             lang = next(iter(new_value)) if len(new_value) == 1 else locale
 107 |             old_value = {lang: old_value or ""}
 108 |         if not isinstance(new_value, dict):
 109 |             lang = next(iter(old_value)) if len(old_value) == 1 else locale
 110 |             new_value = {lang: new_value or ""}
 111 | 
 112 |         languages = set(old_value.keys()) | set(new_value.keys())
 113 |         rows = []
 114 |         for lang in languages:
 115 |             lang_old = old_value.get(lang)
 116 |             lang_new = new_value.get(lang)
 117 |             diff_data = render_diff(lang_old, lang_new)
 118 |             rows.append(
 119 |                 {
 120 |                     "label": None,
 121 |                     "old": lang_old,
 122 |                     "new": lang_new,
 123 |                     "language": lang,
 124 |                     "question": change.get("question"),
 125 |                     "diff_data": diff_data,
 126 |                 }
 127 |             )
 128 |         rows[0]["label"] = label
 129 |         rows[0]["rowspan"] = len(languages)
 130 |         return {"rows": rows, "field": field}
 131 |     else:
 132 |         result["preformatted"] = isinstance(field_obj, models.FileField)
 133 |         result["diff_data"] = render_diff(
 134 |             old_value, new_value, markdown=not result["preformatted"]
 135 |         )
 136 |         if result["preformatted"]:
 137 |             result["diff_data"] = preformat_diff(
 138 |                 result["diff_data"], old_value, new_value
 139 |             )
 140 | 
 141 |     return {"rows": [result], "field": field}
