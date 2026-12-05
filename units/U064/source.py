 415 |     def form_valid(self, form):
 416 |         form.instance.event = self.request.event
 417 |         created = form.instance._state.adding
 418 |         save_options = False
 419 |         if form.cleaned_data.get("variant") in ("choices", "multiple_choice"):
 420 |             changed_options = [
 421 |                 option_form
 422 |                 for option_form in self.formset
 423 |                 if option_form.has_changed()
 424 |                 and (option_form.instance.pk or not option_form["DELETE"].value())
 425 |             ]
 426 |             if form.cleaned_data.get("options") and changed_options:
 427 |                 messages.error(
 428 |                     self.request,
 429 |                     _(
 430 |                         "You cannot change the options and upload an option file at the same time."
 431 |                     ),
 432 |                 )
 433 |                 return self.form_invalid(form)
 434 |             if not form.cleaned_data.get("options"):
 435 |                 if not self.formset.is_valid():
 436 |                     return self.form_invalid(form)
 437 |                 save_options = True
 438 | 
 439 |         old_data = {}
 440 |         if not created:
 441 |             old_obj = self.request.event.questions(manager="all_objects").get(
 442 |                 pk=form.instance.pk
 443 |             )
 444 |             old_data = old_obj.get_instance_data()
 445 | 
 446 |         result = super().form_valid(form, skip_logging=True)
 447 | 
 448 |         if save_options:
 449 |             save_related_formset(self.formset, parent=self.object, fk_field="question")
 450 | 
 451 |         if created:
 452 |             form.instance.log_action(".create", person=self.request.user, orga=True)
 453 |         else:
 454 |             form.instance.log_action(
 455 |                 ".update",
 456 |                 person=self.request.user,
 457 |                 orga=True,
 458 |                 old_data=old_data,
 459 |                 new_data=form.instance.get_instance_data(),
 460 |             )
 461 | 
 462 |         return result
