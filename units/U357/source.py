 243 |     def clean_import_file(self):
 244 |         uploaded_file = self.cleaned_data["import_file"]
 245 |         try:
 246 |             data = json.load(uploaded_file)
 247 |         except (ValueError, UnicodeDecodeError):
 248 |             raise forms.ValidationError(self.JSON_ERROR_MESSAGE) from None
 249 |         return data
