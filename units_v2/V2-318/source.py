 177 |     @classmethod
 178 |     def get_filter_options(cls, event, user):
 179 |         options = super().get_filter_options(event, user)
 180 |         options["can_view_speakers"] = cls.get_can_view_speakers(event, user)
 181 |         if user and user.pk and is_only_reviewer(user, event):
 182 |             options["limit_tracks"] = user.get_reviewer_tracks(event)
 183 |         return options
