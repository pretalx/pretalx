  94 |     @staticmethod
  95 |     def login_url(request):
  96 |         event = getattr(request, "event", None)
  97 |         return str(event.orga_urls.login) if event else reverse("orga:login")
