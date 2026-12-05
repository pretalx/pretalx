 113 |     def save(self, *args, **kwargs):
 114 |         """Saves all changed values to the database."""
 115 |         super().save(*args, **kwargs)
 116 |         for name in self.Meta.hierarkey_fields:
 117 |             field = self.fields.get(name)
 118 |             value = self.cleaned_data[name]
 119 |             if isinstance(value, UploadedFile):
 120 |                 # Delete old file
 121 |                 fname = self._s.get(name, as_type=File)
 122 |                 if fname:
 123 |                     try:
 124 |                         default_storage.delete(fname.name)
 125 |                     except OSError:
 126 |                         logger.exception("Deleting file %s failed.", fname.name)
 127 | 
 128 |                 # Create new file
 129 |                 newname = default_storage.save(self.get_new_filename(value.name), value)
 130 |                 value._name = newname  # noqa: SLF001 -- Django File internal
 131 |                 self._s.set(name, value)
 132 |             elif isinstance(value, File):
 133 |                 # file is unchanged
 134 |                 continue
 135 |             elif not value and isinstance(field, forms.FileField):
 136 |                 # file is deleted
 137 |                 fname = self._s.get(name, as_type=File)
 138 |                 if fname:
 139 |                     try:
 140 |                         default_storage.delete(fname.name)
 141 |                     except OSError:
 142 |                         logger.exception("Deleting file %s failed.", fname.name)
 143 |                 del self._s[name]
 144 |             elif value is None:
 145 |                 del self._s[name]
 146 |             elif self._s.get(name, as_type=type(value)) != value:
 147 |                 self._s.set(name, value)
