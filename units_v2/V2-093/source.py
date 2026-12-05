  26 | def guess_schedule_version(event):
  27 |     if not event.current_schedule:
  28 |         return "0.1"
  29 | 
  30 |     version = event.current_schedule.version
  31 |     prefix = ""
  32 |     separator = ""
  33 |     for separator in (",", ".", "-", "_"):
  34 |         if separator in version:
  35 |             prefix, version = version.rsplit(separator, maxsplit=1)
  36 |             break
  37 |     if version.isdigit():
  38 |         version = str(int(version) + 1)
  39 |         return prefix + separator + version
  40 |     return ""
