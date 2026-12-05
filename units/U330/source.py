  43 |     @staticmethod
  44 |     def session_key_for_request(request, salt):
  45 |         if key := request.session.session_key:
  46 |             return f"{key}!{salt}"
