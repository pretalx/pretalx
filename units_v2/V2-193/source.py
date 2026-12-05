  81 | def search_speakers(qs, query, *, prefix="", include_email=True, or_q=None):
  82 |     aliases = {"search_speaker_name": speaker_name_expression(prefix)}
  83 |     if include_email:
  84 |         aliases["search_speaker_email"] = speaker_email_expression(prefix)
  85 |     filters = or_q or Q()
  86 |     for alias in aliases:
  87 |         filters |= Q(**{f"{alias}__icontains": query})
  88 |     return qs.alias(**aliases).filter(filters)
