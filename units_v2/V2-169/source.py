 277 |     def clean_custom_domain(self):
 278 |         value = normalize_custom_domain(self.cleaned_data["custom_domain"])
 279 |         # Only run the (slow) DNS lookups when the domain has changed.
 280 |         # Run normalization just to be safe.
 281 |         if value == normalize_custom_domain(self.initial.get("custom_domain")):
 282 |             return value
 283 |         value, resolution = validate_custom_domain(value)
 284 |         # Reusing resolved value to avoid running the same DNS call twice.
 285 |         if value and not custom_domain_points_to_site(value, resolution):
 286 |             self.custom_domain_warning = _(
 287 |                 "The domain “{domain}” does not appear to point to {site} yet. "
 288 |                 "It will not work until you set up a CNAME record from your "
 289 |                 "domain to {site}."
 290 |             ).format(domain=value, site=settings.SITE_HOST)
 291 |         return value
