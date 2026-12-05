  31 |     def process_request(self, request):
  32 |         if (
  33 |             "\x00" in request.path
  34 |             or "\x00" in request.META["QUERY_STRING"]
  35 |             or "%00" in request.META["QUERY_STRING"]
  36 |         ):
  37 |             raise BadRequest("Invalid characters in input.")
  38 | 
  39 |         # Multipart form data can contain legitimate null bytes, so we stick
  40 |         # to x-ww-form-urlencoded. PUT and PATCH do not populate request.POST,
  41 |         # so we would have to parse request.body. Scanners stick to GET and
  42 |         # POST most of the time, so that's not worth it for now.
  43 |         if (
  44 |             request.method == "POST"
  45 |             and request.content_type == "application/x-www-form-urlencoded"
  46 |             and any(
  47 |                 "\x00" in item
  48 |                 for key, value_list in request.POST.lists()
  49 |                 for item in (key, *value_list)
  50 |             )
  51 |         ):
  52 |             raise BadRequest("Invalid characters in input.")
