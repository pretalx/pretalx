 169 |     def clean(self):
 170 |         cleaned_data = super().clean()
 171 |         added_submissions = cleaned_data.get("submissions")
 172 |         added_speakers = cleaned_data.get("speakers")
 173 | 
 174 |         if not self.has_filters and not added_submissions and not added_speakers:
 175 |             raise forms.ValidationError(
 176 |                 _(
 177 |                     "Please select at least one filter or specific proposals/speakers as recipients."
 178 |                 )
 179 |             )
 180 | 
 181 |         if self.has_filters:
 182 |             submissions = self.filtered_submissions.select_related(
 183 |                 "track", "submission_type"
 184 |             ).with_sorted_speakers()
 185 |         else:
 186 |             submissions = self.event.submissions.none()
 187 | 
 188 |         if added_submissions:
 189 |             specific_submissions = (
 190 |                 self.event.submissions.filter(code__in=added_submissions)
 191 |                 .select_related("track", "submission_type")
 192 |                 .with_sorted_speakers()
 193 |             )
 194 |             submissions = submissions | specific_submissions
 195 | 
 196 |         current_schedule = self.event.current_schedule
 197 |         if current_schedule:
 198 |             submissions = submissions.prefetch_related(
 199 |                 Prefetch(
 200 |                     "slots",
 201 |                     queryset=current_schedule.talks.filter(
 202 |                         is_visible=True
 203 |                     ).select_related("room"),
 204 |                     to_attr="current_schedule_slots",
 205 |                 )
 206 |             )
 207 | 
 208 |         result = []
 209 |         for submission in submissions:
 210 |             submission.event = self.event
 211 |             slots = getattr(submission, "current_schedule_slots", None) or []
 212 |             if slots:
 213 |                 for slot in slots:
 214 |                     result.extend(
 215 |                         {"submission": submission, "slot": slot, "speaker": speaker}
 216 |                         for speaker in submission.sorted_speakers
 217 |                     )
 218 |             else:
 219 |                 result.extend(
 220 |                     {"submission": submission, "speaker": speaker}
 221 |                     for speaker in submission.sorted_speakers
 222 |                 )
 223 |         if added_speakers:
 224 |             result.extend({"speaker": speaker} for speaker in added_speakers)
 225 | 
 226 |         narrowing = cleaned_data.get("managed_recipients")
 227 |         match narrowing:
 228 |             case "exclude":
 229 |                 result = [entry for entry in result if entry["speaker"].user_id]
 230 |             case "only":
 231 |                 result = [entry for entry in result if not entry["speaker"].user_id]
 232 |         self._recipients = result
 233 | 
 234 |         seen = set()
 235 |         self.unreachable_recipients = []
 236 |         for entry in result:
 237 |             speaker = entry["speaker"]
 238 |             if speaker.pk not in seen and not speaker.effective_email:
 239 |                 self.unreachable_recipients.append(speaker)
 240 |             seen.add(speaker.pk)
 241 | 
 242 |         self.submissionless_placeholder_recipients = (
 243 |             self._submissionless_placeholder_recipients(cleaned_data, result)
 244 |         )
 245 |         self.account_link_placeholders, self.account_link_recipients = (
 246 |             self._account_link_warning(cleaned_data, result)
 247 |         )
 248 |         return cleaned_data
