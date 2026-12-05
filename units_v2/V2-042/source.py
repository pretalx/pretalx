 143 |     def get(self, request, **kwargs):
 144 |         accept_header = request.headers.get("Accept") or ""
 145 | 
 146 |         if getattr(self, "is_html_export", False):  # pragma: no cover
 147 |             # set only by the export_schedule_html management command
 148 |             return super().get(request, **kwargs)
 149 | 
 150 |         # No Accept header or just "*/*" (curl's default) - return text
 151 |         if not accept_header or accept_header.strip() == "*/*":
 152 |             return self.get_text(request, **kwargs)
 153 | 
 154 |         # Anything else listing "*/*" or HTML explicitly
 155 |         if request.accepts("text/html"):
 156 |             return super().get(request, **kwargs)
 157 | 
 158 |         if request.accepts("text/plain"):
 159 |             return self.get_text(request, **kwargs)
 160 | 
 161 |         export_headers = {
 162 |             "frab_xml": ["application/xml", "text/xml"],
 163 |             "frab_json": ["application/json"],
 164 |         }
 165 |         for url_name, headers in export_headers.items():
 166 |             if any(request.accepts(header) for header in headers):
 167 |                 target_url = getattr(self.request.event.urls, url_name).full()
 168 |                 response = HttpResponseRedirect(target_url)
 169 |                 response.status_code = 303
 170 |                 return response
 171 | 
 172 |         return super().get(request, **kwargs)
