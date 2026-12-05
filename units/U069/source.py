 140 |     @transaction.atomic
 141 |     def post(self, request, *args, **kwargs):
 142 |         if request.POST.get("form") == "cancel_email_change":
 143 |             cancel_email_change(request.user)
 144 |             messages.success(request, phrases.base.email_change_cancelled)
 145 |             return redirect("cfp:event.user.view", event=self.request.event.slug)
 146 |         if self.login_form.is_bound and self.login_form.is_valid():
 147 |             speaker = self.request.user.get_speaker(self.request.event)
 148 |             old_data = (
 149 |                 SpeakerProfile.objects.with_user_data()
 150 |                 .get(pk=speaker.pk)
 151 |                 .get_instance_data()
 152 |             )
 153 |             self.login_form.save()
 154 |             if self.login_form.email_change_requested:
 155 |                 messages.info(
 156 |                     request,
 157 |                     phrases.base.email_confirmation_sent
 158 |                     % {"email": self.login_form.cleaned_data["email"]},
 159 |                 )
 160 |             if "contact_email" in self.login_form.changed_data:
 161 |                 speaker.log_action(
 162 |                     "pretalx.user.profile.update",
 163 |                     person=request.user,
 164 |                     old_data=old_data,
 165 |                     new_data=speaker.get_instance_data(),
 166 |                 )
 167 |         elif self.profile_form.is_bound and self.profile_form.is_valid():
 168 |             speaker = self.request.user.get_speaker(self.request.event)
 169 |             old_data = (
 170 |                 SpeakerProfile.objects.with_user_data()
 171 |                 .get(pk=speaker.pk)
 172 |                 .get_instance_data()
 173 |             )
 174 |             self.profile_form.save()
 175 |             if self.profile_form.has_changed():
 176 |                 new_data = self.profile_form.instance.get_instance_data()
 177 |                 speaker.log_action(
 178 |                     "pretalx.user.profile.update",
 179 |                     person=request.user,
 180 |                     old_data=old_data,
 181 |                     new_data=new_data,
 182 |                 )
 183 |         elif self.questions_form.is_bound and self.questions_form.is_valid():
 184 |             speaker = self.request.user.get_speaker(self.request.event)
 185 |             old_questions_data = self.questions_form.serialize_answers()
 186 |             self.questions_form.save()
 187 |             if self.questions_form.has_changed():
 188 |                 new_questions_data = self.questions_form.serialize_answers()
 189 |                 speaker.log_action(
 190 |                     "pretalx.user.profile.update",
 191 |                     person=request.user,
 192 |                     old_data=old_questions_data,
 193 |                     new_data=new_questions_data,
 194 |                 )
 195 |         else:
 196 |             return super().get(request, *args, **kwargs)
 197 | 
 198 |         messages.success(self.request, phrases.base.saved)
 199 |         return redirect("cfp:event.user.view", event=self.request.event.slug)
