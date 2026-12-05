  71 |     def log_action(
  72 |         self,
  73 |         action,
  74 |         data=None,
  75 |         person=None,
  76 |         orga=False,
  77 |         content_object=None,
  78 |         old_data=None,
  79 |         new_data=None,
  80 |     ):
  81 |         if self._state.adding or not isinstance(self.pk, int):
  82 |             return
  83 | 
  84 |         if action.startswith("."):
  85 |             if self.log_prefix:
  86 |                 action = f"{self.log_prefix}{action}"
  87 |             else:
  88 |                 return
  89 | 
  90 |         if old_data is not None or new_data is not None:
  91 |             from pretalx.common.log import compute_log_changes  # noqa: PLC0415 -- thin method
  92 | 
  93 |             changes = compute_log_changes(
  94 |                 drop_sensitive_keys(old_data), drop_sensitive_keys(new_data)
  95 |             )
  96 |             if not changes and not data:
  97 |                 return
  98 |             if changes:
  99 |                 if data is None:
 100 |                     data = {}
 101 |                 data["changes"] = changes
 102 | 
 103 |         if data:
 104 |             if not isinstance(data, dict):
 105 |                 raise TypeError(
 106 |                     f"Logged data should always be a dictionary, not {type(data)}."
 107 |                 )
 108 |             for key in data:
 109 |                 if is_sensitive_key(key):
 110 |                     data[key] = "********" if data[key] else data[key]
 111 |             data = json_roundtrip(data)
 112 | 
 113 |         return ActivityLog.objects.create(
 114 |             person=person,
 115 |             content_object=content_object or self,
 116 |             action_type=action,
 117 |             data=data,
 118 |             is_orga_action=orga,
 119 |             **self._log_event_kwargs(),
 120 |         )
