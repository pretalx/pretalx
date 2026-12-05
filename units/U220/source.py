  91 | def search_submissions(qs, query, *, can_view_speakers, fulltext=False):
  92 |     """Free-text search over submissions.
  93 | 
  94 |     With ``can_view_speakers=False`` the search honours anonymisation: redacted
  95 |     fields are matched against the anonymised value instead of the original.
  96 |     With ``fulltext=True`` the search expands to abstract/description/notes/
  97 |     internal_notes in addition to the per-permission default fields.
  98 |     """
  99 |     if not query:
 100 |         return qs
 101 |     fields = ["code__icontains", "title__icontains"]
 102 |     if fulltext:
 103 |         fields += [
 104 |             "description__icontains",
 105 |             "abstract__icontains",
 106 |             "notes__icontains",
 107 |             "internal_notes__icontains",
 108 |         ]
 109 |     if not can_view_speakers:
 110 |         return _anonymised_search(qs, query, fields)
 111 |     filters = Q()
 112 |     for field in fields:
 113 |         filters |= Q(**{field: query})
 114 |     return search_speakers(
 115 |         qs, query, prefix="speakers__", include_email=False, or_q=filters
 116 |     )
