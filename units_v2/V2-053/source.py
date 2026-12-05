  55 |     @transaction.atomic
  56 |     def handle(self, *args, **options):
  57 |         self.stdout.write(
  58 |             self.style.SUCCESS(
  59 |                 "\nWelcome to pretalx! This is my initialization command, please use it only once."
  60 |             )
  61 |         )
  62 | 
  63 |         if options["interactive"]:
  64 |             self.stdout.write(
  65 |                 "You can abort this command at any time using C-c, and it will save no data."
  66 |             )
  67 |         else:
  68 |             required_env_vars = (
  69 |                 "DJANGO_SUPERUSER_EMAIL",
  70 |                 "DJANGO_SUPERUSER_EMAIL",
  71 |                 organiser_name_env,
  72 |                 organiser_slug_env,
  73 |             )
  74 |             for env_var in required_env_vars:
  75 |                 if not environ.get(env_var):
  76 |                     self.stdout.write(
  77 |                         self.style.ERROR(
  78 |                             f"You must provide the environment variable {env_var} "
  79 |                             "if you run this command in non-interactive mode.\n"
  80 |                             "Please refer to the documentation: https://docs.pretalx.org/administrator/commands/#init"
  81 |                         )
  82 |                     )
  83 |                     sys.exit(-1)
  84 | 
  85 |         self.stdout.write(
  86 |             "\nLet's get you a user with the right to create new events and access every event on this pretalx instance."
  87 |         )
  88 |         call_command("createsuperuser", interactive=options["interactive"])
  89 | 
  90 |         user = User.objects.order_by("-id").filter(is_administrator=True).first()
  91 | 
  92 |         self.stdout.write(
  93 |             "\nLet's also create a first organiser: This will allow you to invite further people and create events."
  94 |         )
  95 |         self.stdout.write("\n")
  96 | 
  97 |         organiser_name = self.get_nonempty(
  98 |             f'Name (e.g. "{organiser_name_default}"): ',
  99 |             organiser_name_env if not options["interactive"] else None,
 100 |         )
 101 |         while True:
 102 |             organiser_slug = self.get_nonempty(
 103 |                 f'Slug (e.g. "{organiser_slug_default}", used in urls): ',
 104 |                 organiser_slug_env if not options["interactive"] else None,
 105 |             )
 106 |             try:
 107 |                 organiser, team = create_organiser_with_team(
 108 |                     name=organiser_name, slug=organiser_slug, users=[user]
 109 |                 )
 110 |             except ValidationError as error:
 111 |                 for message in error.messages:
 112 |                     self.stdout.write(self.style.ERROR(f"  {message}"))
 113 |                 if not options["interactive"]:
 114 |                     sys.exit(-1)
 115 |                 continue
 116 |             break
 117 | 
 118 |         event_url = urljoin(settings.SITE_URL, reverse("orga:event.create"))
 119 |         team_url = urljoin(
 120 |             settings.SITE_URL,
 121 |             reverse(
 122 |                 "orga:organiser.teams.update",
 123 |                 kwargs={"organiser": organiser.slug, "pk": team.pk},
 124 |             ),
 125 |         )
 126 |         self.stdout.write(self.style.SUCCESS("\nNow that this is done, you can:"))
 127 |         self.stdout.write(f" - Create your first event at {event_url}")
 128 |         self.stdout.write(f" - Invite somebody to the organiser team at {team_url}")
