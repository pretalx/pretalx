 110 |     def emit(self, record):
 111 |         request = getattr(record, "request", None)
 112 |         if request and request.path == "/500":
 113 |             return None
 114 |         return super().emit(record)
