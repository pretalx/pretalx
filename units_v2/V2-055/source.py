 221 |     def save(self, *args, **kwargs):
 222 |         update_fields = kwargs.get("update_fields")
 223 |         if self._state.adding or (
 224 |             update_fields and not set(self._file_fields) & set(update_fields)
 225 |         ):
 226 |             return super().save(*args, **kwargs)
 227 | 
 228 |         try:
 229 |             pre_save_instance = self.__class__.objects.get(pk=self.pk)
 230 |         except ObjectDoesNotExist:
 231 |             return super().save(*args, **kwargs)
 232 | 
 233 |         old_files = {}
 234 |         for field in self._file_fields:
 235 |             if old_value := getattr(pre_save_instance, field):
 236 |                 new_value = getattr(self, field)
 237 |                 if new_value and old_value.path != new_value.path:
 238 |                     old_files[field] = old_value.path
 239 | 
 240 |         result = super().save(*args, **kwargs)
 241 |         for field, path in old_files.items():
 242 |             self._schedule_file_cleanup(field=field, path=path)
 243 |         return result
