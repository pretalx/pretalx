 160 |     @context
 161 |     @cached_property
 162 |     def mails(self):
 163 |         if not self.can_view_history:
 164 |             return self.request.event.queued_mails.none()
 165 |         return (
 166 |             self.request.event.queued_mails.filter(to_speakers=self.object)
 167 |             .filter(state=QueuedMailStates.SENT)
 168 |             .distinct()
 169 |             .order_by("-sent")
 170 |         )
