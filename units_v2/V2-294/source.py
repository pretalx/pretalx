  57 | def validate_event_slug_permitted(value):
  58 |     forbidden = [
  59 |         "_global",
  60 |         "__debug__",
  61 |         "api",
  62 |         "csp_report",
  63 |         "events",
  64 |         "download",
  65 |         "healthcheck",
  66 |         "jsi18n",
  67 |         "locale",
  68 |         "metrics",
  69 |         "orga",
  70 |         "redirect",
  71 |         "relay",
  72 |         "widget",
  73 |         "400",
  74 |         "403",
  75 |         "404",
  76 |         "500",
  77 |         "p",
  78 |     ]
  79 |     if value.lower() in forbidden:
  80 |         raise ValidationError(
  81 |             _("Invalid event slug – this slug is reserved: {value}.").format(
  82 |                 value=value
  83 |             ),
  84 |             code="invalid",
  85 |             params={"value": value},
  86 |         )
