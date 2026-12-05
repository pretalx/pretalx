 110 | @receiver(event_copy_data)
 111 | def copy_table_exports(
 112 |     sender,
 113 |     other,
 114 |     question_map,
 115 |     track_map,
 116 |     submission_type_map,
 117 |     tag_map,
 118 |     score_category_map,
 119 |     **kwargs,
 120 | ):
 121 |     from pretalx.common.models.exports import TableExport  # noqa: PLC0415 -- receiver
 122 |     from pretalx.event.models import Event  # noqa: PLC0415 -- receiver
 123 | 
 124 |     source = Event.objects.filter(slug__iexact=other).first()
 125 |     if not source:
 126 |         return
 127 |     exports = list(TableExport.objects.filter(event=source))
 128 |     if not exports:
 129 |         return
 130 |     option_map = _option_map(question_map)
 131 |     for export in exports:
 132 |         export.pk = None
 133 |         export.event = sender
 134 |         export.columns = remap_columns(
 135 |             export.columns or [], question_map, score_category_map
 136 |         )
 137 |         export.ordering = remap_columns(
 138 |             export.ordering or [], question_map, score_category_map
 139 |         )
 140 |         export.filters = remap_filters(
 141 |             export.filters or {},
 142 |             track_map=track_map,
 143 |             submission_type_map=submission_type_map,
 144 |             tag_map=tag_map,
 145 |             question_map=question_map,
 146 |             option_map=option_map,
 147 |         )
 148 |         export.save()
