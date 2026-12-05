 171 | @transaction.atomic
 172 | def merge_speaker_profiles(merged, survivor, *, choices, user=None):
 173 |     log_data = {"merged_code": merged.code, "choices": dict(choices)}
 174 | 
 175 |     for field in MERGE_PROFILE_FIELDS:
 176 |         if choices.get(field) == "merged":
 177 |             setattr(survivor, field, getattr(merged, field))
 178 | 
 179 |     if merged.internal_notes:
 180 |         log_data["internal_notes_merged"] = True
 181 |         if survivor.internal_notes:
 182 |             survivor.internal_notes = (
 183 |                 f"{survivor.internal_notes}\n\n{merged.internal_notes}"
 184 |             )
 185 |         else:
 186 |             survivor.internal_notes = merged.internal_notes
 187 |     if merged.has_arrived and not survivor.has_arrived:
 188 |         survivor.has_arrived = True
 189 |         log_data["has_arrived_merged"] = True
 190 | 
 191 |     discarded_picture = merged.profile_picture
 192 |     if choices.get("picture") == "merged" and merged.profile_picture:
 193 |         discarded_picture = survivor.profile_picture
 194 |         survivor.profile_picture = merged.profile_picture
 195 |         merged.profile_picture = None
 196 |         merged.save(update_fields=["profile_picture"])
 197 |         adopt_profile_picture(survivor, survivor.user)
 198 |     if discarded_picture:
 199 |         # Bump the timestamp so the regular file cleanup picks it up.
 200 |         discarded_picture.save(update_fields=["updated"])
 201 | 
 202 |     if choices.get("availability") == "merged":
 203 |         survivor.availabilities.all().delete()
 204 |         merged.availabilities.update(person=survivor)
 205 |     else:
 206 |         merged.availabilities.all().delete()
 207 | 
 208 |     survivor_answers = {
 209 |         answer.question_id: answer
 210 |         for answer in survivor.answers.select_related("question", "speaker__event")
 211 |     }
 212 |     for answer in merged.answers.select_related("question", "speaker__event"):
 213 |         choice = choices.get(f"question_{answer.question_id}")
 214 |         existing = survivor_answers.get(answer.question_id)
 215 |         if choice == "merged" or (choice is None and existing is None):
 216 |             if existing:
 217 |                 existing.delete()
 218 |             answer.speaker = survivor
 219 |             answer.save(update_fields=["speaker"])
 220 |         else:
 221 |             answer.delete()
 222 | 
 223 |     survivor_submissions = set(
 224 |         SpeakerRole.objects.filter(speaker=survivor).values_list(
 225 |             "submission_id", flat=True
 226 |         )
 227 |     )
 228 |     for role in SpeakerRole.objects.filter(speaker=merged):
 229 |         if role.submission_id in survivor_submissions:
 230 |             role.delete()
 231 |         else:
 232 |             role.speaker = survivor
 233 |             role.save(update_fields=["speaker"])
 234 | 
 235 |     merged.feedback.update(speaker=survivor)
 236 | 
 237 |     for mail in merged.mails.all():
 238 |         mail.to_speakers.add(survivor)
 239 |         mail.to_speakers.remove(merged)
 240 | 
 241 |     merged.delete()
 242 |     survivor.save()
 243 |     survivor.log_action("pretalx.speaker.merge", person=user, data=log_data)
 244 |     return survivor
