   8 | def validate_resource_link_xor_file(*, link, resource):
   9 |     if link and resource:
  10 |         raise ValidationError(
  11 |             _("Please either provide a link or upload a file, you cannot do both!")
  12 |         )
  13 |     if not link and not resource:
  14 |         raise ValidationError(_("Please provide a link or upload a file!"))
