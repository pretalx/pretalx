 526 | def reorder_speakers(submission, *, role_ids, person=None, orga=True):
 527 |     roles = list(submission.speaker_roles.select_related("speaker", "speaker__user"))
 528 |     old_order = "\n".join(f"- {role.speaker.get_display_name()}" for role in roles)
 529 |     role_map = {str(role.pk): role for role in roles}
 530 | 
 531 |     for index, pk in enumerate(role_ids):
 532 |         if pk not in role_map:
 533 |             raise ValueError(f"Unknown speaker role: {pk!r}")
 534 |         role_map[pk].position = index
 535 |     SpeakerRole.objects.bulk_update(role_map.values(), ["position"])
 536 | 
 537 |     new_order = "\n".join(
 538 |         f"- {role_map[pk].speaker.get_display_name()}"
 539 |         for pk in role_ids
 540 |         if pk in role_map
 541 |     )
 542 |     if old_order == new_order:
 543 |         return
 544 |     submission.log_action(
 545 |         "pretalx.submission.speakers.reorder",
 546 |         person=person,
 547 |         orga=orga,
 548 |         old_data={"speakers": old_order},
 549 |         new_data={"speakers": new_order},
 550 |     )
