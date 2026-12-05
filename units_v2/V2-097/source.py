  58 |     def __init__(self, *args, instance, user, **kwargs):
  59 |         event_name = str(instance.event.name)
  60 |         subject = _("Access code for the {event_name} CfP").format(
  61 |             event_name=event_name
  62 |         )
  63 |         text_template = (
  64 |             _("""Hi!
  65 | 
  66 | This is an access code for the {event_name} CfP.""").format(event_name=event_name)
  67 |             + " "
  68 |         )
  69 |         tracks = list(instance.tracks.all())
  70 |         if tracks:
  71 |             track_names = ", ".join(str(t.name) for t in tracks)
  72 |             text_template += (
  73 |                 _(
  74 |                     "It will allow you to submit a proposal to the following track(s): {tracks}."
  75 |                 ).format(tracks=track_names)
  76 |                 + " "
  77 |             )
  78 |         submission_types = list(instance.submission_types.all())
  79 |         if submission_types:
  80 |             type_names = ", ".join(str(t.name) for t in submission_types)
  81 |             text_template += (
  82 |                 _("It is valid for the following session type(s): {types}.").format(
  83 |                     types=type_names
  84 |                 )
  85 |                 + " "
  86 |             )
  87 |         if not tracks and not submission_types:
  88 |             text_template += (
  89 |                 str(_("It will allow you to submit a proposal to our CfP.")) + " "
  90 |             )
  91 |         if instance.valid_until:
  92 |             text_template += (
  93 |                 str(
  94 |                     _("This access code is valid until {date}.").format(
  95 |                         date=instance.valid_until.strftime("%Y-%m-%d %H:%M")
  96 |                     )
  97 |                 )
  98 |                 + " "
  99 |             )
 100 |         text_template += _("""
 101 | Please follow this URL to use the code:
 102 | 
 103 |   {url}
 104 | 
 105 | I’m looking forward to your proposal!
 106 | {inviting_speaker}""")
 107 |         context = get_mail_context(
 108 |             event=instance.event,
 109 |             inviting_user=user,
 110 |             safe_extra_context={"url": instance.urls.cfp_url},
 111 |         )
 112 |         initial = kwargs.get("initial", {})
 113 |         initial["subject"] = truncate_subject(subject)
 114 |         initial["text"] = format_map(text_template, context)
 115 |         kwargs["initial"] = initial
 116 |         super().__init__(*args, **kwargs)
