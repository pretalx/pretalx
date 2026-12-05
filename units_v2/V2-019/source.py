  59 |     def __call__(self, request):
  60 |         host = self.get_host(request)
  61 |         request.host, request.port = split_domain_port(host)
  62 |         request.uses_custom_domain = False
  63 |         request.event = None
  64 | 
  65 |         try:
  66 |             url = resolve(request.path_info)
  67 |         except Resolver404:
  68 |             # Try to attach the domain to use it for themeing the error page.
  69 |             self._attach_event_from_path(request)
  70 |             raise
  71 | 
  72 |         request.is_orga_url = "orga" in url.namespaces or (
  73 |             "plugins" in url.namespaces and request.path.startswith("/orga/")
  74 |         )
  75 | 
  76 |         self._attach_event(request, url)
  77 |         if response := self._handle_domain(request, url, host):
  78 |             return response
  79 | 
  80 |         self._select_locale(request)
  81 | 
  82 |         if (
  83 |             request.event
  84 |             and url.namespaces
  85 |             and url.namespaces[0] == "plugins"
  86 |             and len(url.namespaces) > 1
  87 |         ):
  88 |             plugin = url.namespaces[1]
  89 |             app = apps.get_app_config(plugin)
  90 |             visible = getattr(app.PretalxPluginMeta, "visible", True)
  91 |             if visible and plugin not in request.event.plugin_list:
  92 |                 raise Http404
  93 | 
  94 |         is_exempt = (
  95 |             url.url_name in ("export", "event.css", "widget.messages")
  96 |             if "agenda" in url.namespaces
  97 |             else request.path.startswith("/api/")
  98 |         )
  99 | 
 100 |         if request.is_orga_url:
 101 |             response = self._handle_orga_url(request, url)
 102 |             if response:
 103 |                 return self._update_csp(request, response)
 104 |         if request.event:
 105 |             with scope(event=request.event):
 106 |                 response = self.get_response(request)
 107 |         else:
 108 |             response = self.get_response(request)
 109 | 
 110 |         if is_exempt and "Access-Control-Allow-Origin" not in response:
 111 |             response["Access-Control-Allow-Origin"] = "*"
 112 |         return self._update_csp(request, response)
