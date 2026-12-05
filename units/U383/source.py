  41 |     @cached_property
  42 |     def avatar_url(self):
  43 |         """Relative avatar URL, safe for use in HTML templates served from any
  44 |         host (main site or an event's custom domain).
  45 | 
  46 |         For absolute URLs (API responses, exports, widget data, emails), use
  47 |         :meth:`get_avatar_url` instead.
  48 |         """
  49 |         if self.profile_picture_id:
  50 |             return self.profile_picture.avatar_url
