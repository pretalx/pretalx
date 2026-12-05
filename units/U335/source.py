 414 | def render_export(event, user, config, file):
 415 |     serializer_class = get_table_serializer(event, config.get("serializer"))
 416 |     if serializer_class is None:
 417 |         raise ExportError("unknown format")
 418 |     serializer = serializer_class(event, options=config.get("serializer_options"))
 419 |     with timezone.override(event.tz):
 420 |         table = build_export_table(event, user, config)
 421 |         serializer.export(table, file)
