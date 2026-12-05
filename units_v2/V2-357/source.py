1087 |     @cached_property
1088 |     def raw_submission_timeline_data(self):
1089 |         talk_ids = [submission.id for submission in self.submissions]
1090 |         data = Counter(
1091 |             log.timestamp.astimezone(self.request.event.tz).date()
1092 |             for log in ActivityLog.objects.filter(
1093 |                 event=self.request.event,
1094 |                 action_type="pretalx.submission.create",
1095 |                 content_type=ContentType.objects.get_for_model(Submission),
1096 |                 object_id__in=talk_ids,
1097 |             )
1098 |         )
1099 |         dates = data.keys()
1100 |         if len(dates) > 1:
1101 |             date_range = rrule.rrule(
1102 |                 rrule.DAILY,
1103 |                 count=(max(dates) - min(dates)).days + 1,
1104 |                 dtstart=min(dates),
1105 |             )
1106 |             return sorted(
1107 |                 (
1108 |                     {"x": date.date().isoformat(), "y": data.get(date.date(), 0)}
1109 |                     for date in date_range
1110 |                 ),
1111 |                 key=lambda x: x["x"],
1112 |             )
