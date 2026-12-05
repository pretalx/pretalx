  59 |     def handle(self, *args, **options):
  60 |         if self.is_non_interactive(options):
  61 |             options["verbosity"] = 0
  62 | 
  63 |         if options.pop("print_sql", None):
  64 |             connection.force_debug_cursor = True
  65 |             logger = logging.getLogger("django.db.backends")
  66 |             logger.setLevel(logging.DEBUG)
  67 |             # Further configuration for logger handler can be added here if needed
  68 |             # For example, to ensure output goes to stdout/stderr:
  69 |             if not logger.handlers:
  70 |                 handler = logging.StreamHandler()
  71 |                 logger.addHandler(handler)
  72 | 
  73 |         if options.pop("unsafe_disable_scopes", None):
  74 |             with scopes_disabled():
  75 |                 return super().handle(*args, **options)
  76 | 
  77 |         event_slug_str = options.pop("event", None)
  78 |         if not event_slug_str:
  79 |             self.stdout.write(
  80 |                 self.style.ERROR(
  81 |                     "Call this command with an --event or disable scoping with --unsafe-disable-scopes!"
  82 |                 )
  83 |             )
  84 |             sys.exit(-1)
  85 | 
  86 |         event = Event.objects.filter(slug__iexact=event_slug_str.strip()).first()
  87 |         if not event:
  88 |             self.stdout.write(self.style.ERROR("Event not found!"))
  89 |             sys.exit(-1)
  90 |         self.scoped_event = event
  91 | 
  92 |         if (
  93 |             options["no_startup"]
  94 |             or os.environ.get("PYTHONSTARTUP")
  95 |             or self.is_non_interactive(options)
  96 |         ):
  97 |             # The user wants to skip startup execution or has their own startup file,
  98 |             # or we aren’t opening an interactive shell at all.
  99 |             with scope(event=event):
 100 |                 return super().handle(*args, **options)
 101 | 
 102 |         # We’re setting the local event variable to the scoped event in a namedtempfile
 103 |         # and are setting that to os.environ
 104 |         runline = f"event = Event.objects.get(slug='{event.slug}')"
 105 |         startup_file_name = None
 106 | 
 107 |         try:
 108 |             with tempfile.NamedTemporaryFile(
 109 |                 mode="w+", suffix=".py", delete=False
 110 |             ) as f:
 111 |                 startup_file_name = f.name
 112 |                 f.write(runline)
 113 |             os.environ["PYTHONSTARTUP"] = startup_file_name
 114 |             use_ipython_style = False
 115 |             interface = options.get("interface")
 116 |             if interface not in ("bpython", "python"):
 117 |                 with suppress(ImportError):
 118 |                     import IPython  # noqa: F401, PLC0415 -- optional dependency
 119 | 
 120 |                     use_ipython_style = True
 121 | 
 122 |             if use_ipython_style:
 123 |                 self.stdout.write(self.style.SUCCESS("In [0]: ") + "event")
 124 |                 self.stdout.write(self.style.ERROR("Out[0]: ") + repr(event))
 125 |             else:
 126 |                 self.stdout.write(self.style.SUCCESS(">>> event"))
 127 |                 self.stdout.write(self.style.SUCCESS(repr(event)))
 128 |             self.stdout.write()
 129 | 
 130 |             with scope(event=event):
 131 |                 return super().handle(*args, **options)
 132 |         finally:
 133 |             if (
 134 |                 "PYTHONSTARTUP" in os.environ
 135 |             ):  # pragma: no branch -- only untaken on tempfile creation failure
 136 |                 del os.environ["PYTHONSTARTUP"]
 137 | 
 138 |             if startup_file_name:
 139 |                 startup_file = Path(startup_file_name)
 140 |                 if startup_file.exists():
 141 |                     startup_file.unlink()
