 114 | def custom_domain_points_to_site(value, custom_resolution=None):
 115 |     """The custom domain SHOULD resolve to the main site.
 116 | 
 117 |     DNS is complex, so we can’t block on this, but we can show a
 118 |     warning when an organiser changes their domain and the value
 119 |     does not look right. Supports CNAME.
 120 |     """
 121 |     if not value:
 122 |         return True
 123 |     site_host = settings.SITE_HOST
 124 |     if not site_host:
 125 |         return True
 126 |     if custom_resolution is None:
 127 |         custom_host = value[len("https://") :].split(":")[0]
 128 |         try:
 129 |             custom_resolution = _resolve_host(custom_host)
 130 |         except OSError:
 131 |             # Unresolvable custom domains are already hard-rejected by
 132 |             # validate_custom_domain; nothing to warn about here.
 133 |             return True
 134 |     custom_canonical, custom_ips = custom_resolution
 135 |     try:
 136 |         site_canonical, site_ips = _resolve_host(site_host)
 137 |     except OSError:
 138 |         logger.warning(
 139 |             "Cannot resolve own site host %r; skipping the custom domain "
 140 |             "pointing check for %r. Domain verification is inert until the "
 141 |             "site host resolves.",
 142 |             site_host,
 143 |             value,
 144 |         )
 145 |         return True
 146 |     return custom_canonical == site_canonical or bool(custom_ips & site_ips)
