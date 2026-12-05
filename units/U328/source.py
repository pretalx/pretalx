  64 |     def __call__(self, request):
  65 |         return self._gate(request) or self.get_response(request)
