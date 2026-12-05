 116 |     def __init__(
 117 |         self, *args, event, filtered_submissions=None, has_filters=False, **kwargs
 118 |     ):
 119 |         self.event = event
 120 |         self.filtered_submissions = (
 121 |             event.submissions.none()
 122 |             if filtered_submissions is None
 123 |             else filtered_submissions
 124 |         )
 125 |         self.has_filters = has_filters
 126 |         super().__init__(*args, event=event, **kwargs)
 127 |         self.fields["submissions"].choices = [
 128 |             (sub.code, sub.title) for sub in self.event.submissions.order_by("title")
 129 |         ]
 130 |         speakers_field = self.fields["speakers"]
 131 |         speakers_field.queryset = filter_reachable(
 132 |             submitters_for_event(self.event, include_bare=True)
 133 |         ).order_by(Lower("effective_name"))
 134 |         speakers_field.label_from_instance = lambda obj: obj.get_display_name()
 135 |         if len(self.event.locales) > 1:
 136 |             self.fields["subject"].help_text = _(
 137 |                 "If you provide only one language, that language will be used for all emails. If you provide multiple languages, the best fit for each speaker will be used."
 138 |             )
 139 |         self.warnings = []
