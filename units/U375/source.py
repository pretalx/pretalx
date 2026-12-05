 205 |     def get_async_download_filename(self):
 206 |         name = slugify(self.get_export_name()) or "export"
 207 |         timestamp = localtime(timezone=self.request.event.tz).strftime("%Y-%m-%d_%H-%M")
 208 |         return (
 209 |             f"{self.request.event.slug}_{name}_{timestamp}.{self.serializer.extension}"
 210 |         )
