 276 |     def get_object(self):
 277 |         speaker = super().get_object()
 278 |         if speaker.user_id:
 279 |             raise Http404
 280 |         return speaker
