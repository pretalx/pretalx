 262 |     def delete_files(self):
 263 |         for picture in self.pictures.all():
 264 |             picture.delete()
 265 |         return super().delete_files()
