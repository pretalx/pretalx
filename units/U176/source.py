 138 |     def clean(self):
 139 |         super().clean()
 140 |         event = self.event
 141 |         errors = {}
 142 |         for field in ("start", "end"):
 143 |             try:
 144 |                 validate_slot_within_event(getattr(self, field), event=event)
 145 |             except ValidationError as exc:
 146 |                 errors[field] = exc.messages
 147 |         try:
 148 |             validate_slot_time_range(start=self.start, end=self.end)
 149 |         except ValidationError as exc:
 150 |             errors.setdefault("end", []).extend(exc.messages)
 151 |         if self.room_id and self.room.hidden:
 152 |             errors["room"] = [ROOM_HIDDEN_ERROR]
 153 |         if errors:
 154 |             raise ValidationError(errors)
