 100 | def read_config_files(config):
 101 |     if config_file := os.environ.get("PRETALX_CONFIG_FILE"):
 102 |         config_files = [Path(config_file)]
 103 |         with config_files[0].open(encoding="utf-8") as fp:
 104 |             config.read_file(fp)
 105 |     elif os.environ.get("PRETALX_SKIP_DEFAULT_CONFIG_FILES"):
 106 |         # In tests, we do not want to pick up system config files unless
 107 |         # specified via env var
 108 |         config_files = []
 109 |     else:
 110 |         config_files = [
 111 |             Path(path)
 112 |             for path in config.read(
 113 |                 [
 114 |                     Path("/etc/pretalx/pretalx.cfg"),
 115 |                     Path.home() / ".pretalx.cfg",
 116 |                     Path(__file__).parents[3] / "pretalx.cfg",
 117 |                 ],
 118 |                 encoding="utf-8",
 119 |             )
 120 |         ]
 121 |     return (config, config_files or [])
