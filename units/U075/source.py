  91 | def log_initial():
  92 |     with suppress(Exception):  # geteuid is not available on all OS
  93 |         if os.geteuid() == 0:
  94 |             print_line("You are running pretalx as root, why?", bold=True)
  95 | 
  96 |     if not getattr(settings, "CONFIG_FILES", None):
  97 |         # We are running with weird/test settings, skip output
  98 |         return
  99 | 
 100 |     db_settings = settings.DATABASES.get("default") or {}
 101 |     db_backend = db_settings.get("ENGINE", "").rsplit(".")[-1]
 102 |     # Lines is a list of (text, bold)
 103 |     lines = [
 104 |         (f"pretalx v{__version__}", True),
 105 |         (f"Settings:  {', '.join(str(path) for path in settings.CONFIG_FILES)}", False),
 106 |         (f"Database:  {db_settings.get('NAME')} ({db_backend})", False),
 107 |         (f"Logging:   {settings.LOG_DIR}", False),
 108 |         (f"Python:    {executable}", False),
 109 |         (f"Source:    {Path(__file__).parent.parent.parent}", False),
 110 |     ]
 111 |     if settings.PLUGINS:
 112 |         plugin_lines = textwrap.wrap(", ".join(settings.PLUGINS), width=92)
 113 |         lines.append((f"Plugins:   {plugin_lines[0]}", False))
 114 |         lines += [(" " * 11 + line, False) for line in plugin_lines[1:]]
 115 |     if settings.DEBUG:
 116 |         lines += [("DEVELOPMENT MODE, DO NOT USE IN PRODUCTION!", True)]
 117 |     image = """
 118 | ┏━━━━━━━━━━┓
 119 | ┃  ┌─·──╮  ┃
 120 | ┃  │  O │  ┃
 121 | ┃  │ ┌──╯  ┃
 122 | ┃  └─┘     ┃
 123 | ┗━━━┯━┯━━━━┛
 124 |     ╰─╯
 125 |     """.strip().split("\n")
 126 |     img_width = len(image[0])
 127 |     image[-1] += " " * (img_width - len(image[-1]))
 128 |     image += [" " * img_width for _ in repeat(None, (len(lines) - len(image)))]
 129 | 
 130 |     lines = [(f"{image[no]}  {line[0]}", line[1]) for no, line in enumerate(lines)]
 131 | 
 132 |     size = max(len(line[0]) for line in lines) + 4
 133 |     start_box(size)
 134 |     for line in lines:
 135 |         print_line(line[0], box=True, bold=line[1], size=size)
 136 |     end_box(size)
