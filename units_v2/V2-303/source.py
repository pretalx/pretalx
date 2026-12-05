  58 | def queued_mail_filters(context):
  59 |     filters = [SearchFilter(search=search_mails)]
  60 |     if not context.get("sent"):
  61 |         filters.append(
  62 |             MailStatusFilter(
  63 |                 name="status",
  64 |                 field="computed_state",
  65 |                 label=pgettext_lazy("email delivery status", "Status"),
  66 |                 with_counts=True,
  67 |             )
  68 |         )
  69 |     filters.append(
  70 |         MailTrackFilter(
  71 |             name="track",
  72 |             field="submissions__track",
  73 |             label=_("Tracks"),
  74 |             with_counts=True,
  75 |             count_attr="mail_count",
  76 |             distinct=True,
  77 |         )
  78 |     )
  79 |     return filters
