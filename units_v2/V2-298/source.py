  17 | def validate_team_has_permission(data):
  18 |     if not any(data.get(field) for field in TEAM_PERMISSION_FIELDS):
  19 |         raise ValidationError(_("Please pick at least one permission for this team!"))
