 243 |     def get_object(self):
 244 |         speaker = super().get_object()
 245 |         if not speaker.user:
 246 |             raise Http404
 247 |         return speaker
