  54 | @app.task(name="pretalx.cleanup_file")
  55 | def task_cleanup_file(*, model: str, pk, field: str, path: str):
  56 |     from pretalx.common.models.file import CachedFile  # noqa: PLC0415 -- leaf
  57 |     from pretalx.event.models import Event  # noqa: PLC0415 -- leaf
  58 |     from pretalx.person.models import ProfilePicture, SpeakerInformation, User  # noqa: PLC0415 -- leaf
  59 |     from pretalx.submission.models import Answer, Resource, Submission  # noqa: PLC0415 -- leaf
  60 | 
  61 |     models = {
  62 |         "Answer": Answer,
  63 |         "Cachedfile": CachedFile,
  64 |         "Event": Event,
  65 |         "Profilepicture": ProfilePicture,
  66 |         "Resource": Resource,
  67 |         "Speakerinformation": SpeakerInformation,
  68 |         "Submission": Submission,
  69 |         "User": User,
  70 |     }
  71 |     if model not in models:
  72 |         return
  73 | 
  74 |     with scopes_disabled():
  75 |         # The instance may be deleted, or have switched to a different file.
  76 |         # In both cases we want to delete the actual file.
  77 |         instance = models[model].objects.filter(pk=pk).first()
  78 |         if instance:
  79 |             file = getattr(instance, field, None)
  80 |             if file and file.path == path:
  81 |                 return
  82 | 
  83 |         real_path = Path(path)
  84 |         if real_path.exists():
  85 |             try:
  86 |                 default_storage.delete(path)
  87 |             except OSError:
  88 |                 logger.exception("Deleting file %s failed.", path)
