  65 | def _remap_filter(
  66 |     param, values, *, track_map, submission_type_map, tag_map, question_map, option_map
  67 | ):
  68 |     values = [str(value) for value in values]
  69 |     if param == "track":
  70 |         return param, _remap_values(values, track_map)
  71 |     if param == "submission_type":
  72 |         return param, _remap_values(values, submission_type_map)
  73 |     if param == "tags":
  74 |         return param, _remap_values(values, tag_map)
  75 |     if param.startswith(QUESTION_PREFIX):
  76 |         new_param = _remap_prefixed(param, QUESTION_PREFIX, question_map)
  77 |         if not new_param:
  78 |             return None, []
  79 |         options = option_map.get(int(param.removeprefix(QUESTION_PREFIX)))
  80 |         if not options:
  81 |             return new_param, values
  82 |         return new_param, _remap_option_values(values, options)
  83 |     return param, values
