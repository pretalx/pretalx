 169 |     def value_to_recipients(self, record):
 170 |         recipients = [
 171 |             speaker.get_display_name() for speaker in record.to_speakers.all()
 172 |         ]
 173 |         if record.to:
 174 |             recipients.append(record.to)
 175 |         return recipients
