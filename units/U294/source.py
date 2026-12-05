 550 |     def perform_action(self):
 551 |         try:
 552 |             hide_room(
 553 |                 self.object, log_kwargs={"person": self.request.user, "orga": True}
 554 |             )
 555 |         except ValidationError:
 556 |             messages.error(self.request, ROOM_IN_USE_ERROR)
 557 |         else:
 558 |             messages.success(self.request, _("The room has been hidden."))
