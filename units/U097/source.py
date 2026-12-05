  48 |     def save(self, *args, **kwargs):
  49 |         # The organiser has eyes on the plain-text body now; any cached
  50 |         # HTML rendering is stale. Drop it so delivery_html() falls back
  51 |         # to regenerating from the edited text at send time. This removes
  52 |         # some escaping, as we now have to assume that all content in
  53 |         # the text is meant to be parsed as Markdown and is trusted, as
  54 |         # it has been reviewed and modified by an organiser.
  55 |         if self.has_changed() and "text" in self.changed_data:
  56 |             self.instance.text_html = None
  57 |         obj = super().save(*args, **kwargs)
  58 |         if self.has_changed() and "to" in self.changed_data:
  59 |             addresses = list(
  60 |                 {
  61 |                     address.strip().lower()
  62 |                     for address in (obj.to or "").split(",")
  63 |                     if address.strip()
  64 |                 }
  65 |             )
  66 |             found_addresses = []
  67 |             for address in addresses:
  68 |                 speaker = speaker_by_email(obj.event, address)
  69 |                 if speaker:
  70 |                     obj.to_speakers.add(speaker)
  71 |                     found_addresses.append(address)
  72 |             addresses = set(addresses) - set(found_addresses)
  73 |             addresses = ",".join(addresses) if addresses else ""
  74 |             obj.to = addresses
  75 |             obj.save()
  76 |         return obj
