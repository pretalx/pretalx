  34 |     def __init__(
  35 |         self,
  36 |         schedule,
  37 |         with_accepted=None,
  38 |         with_breaks=None,
  39 |         talks_filter=None,
  40 |         with_tags=None,
  41 |     ):
  42 |         super().__init__(schedule)
  43 |         if with_tags is not None:
  44 |             self.with_tags = with_tags
  45 |         if with_accepted is not None:
  46 |             self.with_accepted = with_accepted
  47 |         if with_breaks is not None:
  48 |             self.with_breaks = with_breaks
  49 |         if talks_filter is not None:
  50 |             self.talks_filter = talks_filter
