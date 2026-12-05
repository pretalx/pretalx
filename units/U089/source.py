 186 |     def _handle_domain(self, request, url, host):
 187 |         if url.url_name in ANY_DOMAIN_ALLOWED or request.path.startswith("/api/"):
 188 |             return None
 189 | 
 190 |         default_domain, default_port = split_domain_port(settings.SITE_NETLOC)
 191 |         on_default_domain = (
 192 |             request.host == default_domain and request.port == default_port
 193 |         )
 194 |         # Debug and local hosts count as default domains
 195 |         request.uses_custom_domain = (
 196 |             not on_default_domain
 197 |             and not settings.DEBUG
 198 |             and request.host not in LOCAL_HOST_NAMES
 199 |         )
 200 | 
 201 |         if request.event:
 202 |             return self._handle_event_domain(request)
 203 | 
 204 |         if not request.uses_custom_domain:
 205 |             # Non-event requests on default domains or debug/local domains are fine
 206 |             return None
 207 | 
 208 |         if request.path.startswith("/orga"):
 209 |             # Non-event orga pages belong on the main domain.
 210 |             return redirect(urljoin(settings.SITE_URL, request.get_full_path()))
 211 | 
 212 |         if events := events_for_custom_domain(
 213 |             request.scheme, host, domain=request.host
 214 |         ):
 215 |             # Non-event page on custom domain is redirected to most recent event if possible
 216 |             request.custom_domain_events = events
 217 |             public_event = events.filter(is_public=True).first()
 218 |             if public_event:
 219 |                 return redirect(public_event.urls.base.full())
 220 |             # Events exist, but no public ones. We accept leaking the domain (which
 221 |             # we do anyways by serving a cert) and show the start page instead of
 222 |             # confusing organisers with a 404.
 223 |             return None
 224 | 
 225 |         # No event given, and we do not know the host requested. This should never happen,
 226 |         # as the web server should not have forwarded this request (and provided a cert
 227 |         # for it) without knowing it lives here; but caching and races can still happen.
 228 |         raise DisallowedHost(f"Unknown host: {host}")
