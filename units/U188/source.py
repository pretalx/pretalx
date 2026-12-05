  26 | def validate_attendee_signup_settings(value):
  27 |     if value is None:
  28 |         return
  29 |     if not isinstance(value, dict):
  30 |         raise ValidationError(
  31 |             "Attendee signup settings must be a dictionary.", code="not_dict"
  32 |         )
  33 |     domains = value.get("signup_domains") or []
  34 |     if not isinstance(domains, list):
  35 |         raise ValidationError(
  36 |             "signup_domains must be a list of domain strings.", code="domains_not_list"
  37 |         )
  38 |     for domain in domains:
  39 |         validate_domain_name(domain)
