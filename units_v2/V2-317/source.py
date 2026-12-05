 116 |     def column_prefetches(self, columns):
 117 |         lookups = [name for name in ("tags", "resources") if name in columns]
 118 |         slot_columns = {
 119 |             "room",
 120 |             "start",
 121 |             "start_date",
 122 |             "start_time",
 123 |             "end",
 124 |             "end_date",
 125 |             "end_time",
 126 |         }
 127 |         if self.event and columns & slot_columns:
 128 |             lookups.append(current_slots_prefetch(self.event))
 129 |         return lookups
