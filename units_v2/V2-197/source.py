 145 |     def copy_data_from(self, other_cfp, skip_attributes=None):
 146 |         # default_type gets set by pretalx.event.domain.event.copy_event_data
 147 |         clonable_attributes = [
 148 |             "headline",
 149 |             "text",
 150 |             "opening",
 151 |             "deadline",
 152 |             "settings",
 153 |             "fields",
 154 |         ]
 155 |         if skip_attributes:
 156 |             clonable_attributes = [
 157 |                 attr for attr in clonable_attributes if attr not in skip_attributes
 158 |             ]
 159 |         for field in clonable_attributes:
 160 |             setattr(self, field, getattr(other_cfp, field))
 161 |         self.save()
