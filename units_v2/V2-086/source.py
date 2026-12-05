 350 |     def get_context_data(self, **kwargs):
 351 |         context = super().get_context_data(**kwargs)
 352 |         if self.history_log_entries:
 353 |             context["tablist"] = {"email": _("Email"), **self.history_tablist}
 354 |         if self.permission_action == "edit":
 355 |             send_label = (
 356 |                 _("Save and retry") if self.object.has_error else _("Save and send")
 357 |             )
 358 |             context["submit_buttons"] = [
 359 |                 Button(),
 360 |                 Button(name="form", value="send", color="secondary", label=send_label),
 361 |             ]
 362 |             context["submit_buttons_extra"] = [
 363 |                 delete_link(href=self.object.urls.delete, label=_("Discard")),
 364 |                 delete_link(
 365 |                     href=f"{self.object.urls.delete}?all",
 366 |                     label=_("Discard all from this template"),
 367 |                 ),
 368 |             ]
 369 |         elif self.object.state != QueuedMailStates.DRAFT:
 370 |             if pk := self.object.template_id:
 371 |                 context["copy_to_draft_url"] = (
 372 |                     f"{self.request.event.orga_urls.compose_mails_sessions}?template={pk}"
 373 |                 )
 374 |                 context["copy_to_draft_method"] = "get"
 375 |             else:
 376 |                 context["copy_to_draft_url"] = self.object.urls.copy
 377 |                 context["copy_to_draft_method"] = "post"
 378 |         return context
