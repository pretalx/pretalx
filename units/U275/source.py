  35 | def get_database_info():
  36 |     # Best-effort telemetry via Django's backend API. Any failure must degrades
  37 |     # to "unknown" rather than aborting the update check.
  38 |     vendor = "unknown"
  39 |     version = "unknown"
  40 |     try:
  41 |         vendor = connection.vendor
  42 |         version = ".".join(str(part) for part in connection.get_database_version())
  43 |     except Exception as e:  # noqa: BLE001 -- never break telemetry
  44 |         logger.debug("Could not determine database info: %s", e)
  45 | 
  46 |     return {"type": vendor, "version": version}
