  13 | def api_exception_handler(exc, context):
  14 |     if isinstance(exc, exceptions.APIException):
  15 |         logger.debug("API Exception [%s]: %s", exc.status_code, json.dumps(exc.detail))
  16 | 
  17 |     return exception_handler(exc, context)
