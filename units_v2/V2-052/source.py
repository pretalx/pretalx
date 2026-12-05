  54 |     def build_event(self, end_stage, slug):
  55 |         administrators = User.objects.filter(is_administrator=True)
  56 |         if not administrators:
  57 |             self.stdout.write(
  58 |                 self.style.ERROR(
  59 |                     'Please run the "init" command to create an administrator user.'
  60 |                 )
  61 |             )
  62 |             return None
  63 |         organiser, team = create_organiser_with_team(
  64 |             name="DemoCon Org", slug=f"{slug}org", users=administrators
  65 |         )
  66 |         match end_stage:
  67 |             case "cfp":
  68 |                 event_start = now() + dt.timedelta(days=35)
  69 |             case "review":
  70 |                 event_start = now() + dt.timedelta(days=25)
  71 |             case "over":
  72 |                 event_start = now() - dt.timedelta(days=10)
  73 |             case _:  # end_stage == 'schedule'
  74 |                 event_start = now() - dt.timedelta(days=1)
  75 |         self.bs = self.fake.bs()
  76 |         self.catch_phrase = self.fake.catch_phrase()
  77 |         intro = f"We provide a {self.catch_phrase.lower()} to {self.bs}."
  78 |         disclaimer = """This is an automatically generated event to test and showcase pretalx features.
  79 | Feel free to look around, but don\'t be alarmed if something doesn\'t quite make sense. You can always create your own free test event at [pretalx.com](https://pretalx.com)!"""
  80 |         with scopes_disabled():
  81 |             event = create_event(
  82 |                 organiser=organiser,
  83 |                 locales=["en"],
  84 |                 name="DemoCon",
  85 |                 slug=slug,
  86 |                 is_public=True,
  87 |                 date_from=event_start.date(),
  88 |                 date_to=event_start.date() + dt.timedelta(days=2),
  89 |                 timezone="Europe/Berlin",
  90 |                 email=self.fake.user_name() + "@example.org",
  91 |                 primary_color=None if settings.DEBUG else self.fake.hex_color(),
  92 |                 locale="en",
  93 |                 landing_page_text=f"# Welcome to DemoCon!\n\n{intro}\n\n{disclaimer}",
  94 |             )
  95 |         with scope(event=event):
  96 |             team.limit_events.add(event)
  97 |             SubmissionType.objects.create(
  98 |                 event=event, name="Workshop", default_duration=90
  99 |             )
 100 | 
 101 |             event.display_settings["header_pattern"] = random.choice(  # noqa: S311  -- test data
 102 |                 ("plain", "pcb", "bubbles", "signal", "topo", "graph")
 103 |             )
 104 |             event.save()
 105 | 
 106 |             for _ in range(self.fake.random_int(min=2, max=5)):
 107 |                 Track.objects.create(
 108 |                     event=event,
 109 |                     name=self.fake.catch_phrase().split()[0],
 110 |                     color=self.fake.hex_color(),
 111 |                 )
 112 |             state = "open" if end_stage == "cfp" else "closed"
 113 |             event.cfp.headline = f"DemoCon submissions are {state}!"
 114 |             track_text = "\n".join(f"- {track.name}" for track in event.tracks.all())
 115 |             event.cfp.text = f"""This is the Call for Participation for DemoCon!\n\n{intro}\n\n
 116 | 
 117 | We are always on the look-out for speakers who can provide {self.fake.bs()} – if that is you, please submit a talk or a workshop! We accept submissions for the following tracks:
 118 | 
 119 | {track_text}
 120 | 
 121 | We explicitly encourage new speakers and multiple submissions per person.
 122 | If you have any interest in {self.fake.catch_phrase().lower()}, {self.fake.catch_phrase().lower()}, {self.fake.catch_phrase().lower()} – or something else you think matches our conference, please submit your proposal!
 123 | 
 124 | {disclaimer}
 125 | """
 126 |             event.cfp.deadline = event.datetime_from - dt.timedelta(days=60)
 127 |             event.cfp.save()
 128 |             event.settings.review_max_score = 2
 129 |             self.event = event
 130 |             self.build_room()
 131 |             self.build_room()
 132 |         return event
