  14 | def draw_schedule_list(data):
  15 |     result = ""
  16 |     for date in data:
  17 |         talk_list = sorted(
  18 |             (talk for room in date["rooms"] for talk in room.get("talks", [])),
  19 |             key=lambda x: x.start,
  20 |         )
  21 |         if talk_list:
  22 |             result += "\n\033[33m{:%Y-%m-%d}\033[0m\n".format(date["start"])
  23 |             result += "".join(
  24 |                 f"* \033[33m{talk.start:%H:%M}\033[0m "
  25 |                 + (
  26 |                     "{}, {} ({}); in {}\n".format(
  27 |                         strip_control_characters(talk.submission.title),
  28 |                         strip_control_characters(talk.submission.display_speaker_names)
  29 |                         or _("No speakers"),
  30 |                         talk.submission.content_locale,
  31 |                         strip_control_characters(talk.room.name),
  32 |                     )
  33 |                     if talk.submission
  34 |                     else f"{strip_control_characters(talk.description)} in {strip_control_characters(talk.room.name)}\n"
  35 |                 )
  36 |                 for talk in talk_list
  37 |             )
  38 |     return result
