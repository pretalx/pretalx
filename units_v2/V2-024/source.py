1300 |     @transaction.atomic
1301 |     def post(self, request, *args, **kwargs):
1302 |         cfp = request.event.cfp
1303 |         form = CfPFieldConfigForm(
1304 |             request.POST, field_key=self.field_key, event=request.event
1305 |         )
1306 | 
1307 |         if not form.is_valid():
1308 |             ctx = {
1309 |                 "step_id": self.step_id,
1310 |                 "field_key": self.field_key,
1311 |                 "field_label": self.field_label,
1312 |                 "form": form,
1313 |             }
1314 |             return render(request, "orga/cfp/editor.html#field-modal", ctx)
1315 | 
1316 |         if self.field_key not in cfp.fields:
1317 |             cfp.fields[self.field_key] = default_fields().get(self.field_key, {}).copy()
1318 | 
1319 |         cfp.fields[self.field_key]["visibility"] = form.cleaned_data["visibility"]
1320 | 
1321 |         if "min_length" in form.fields:
1322 |             cfp.fields[self.field_key]["min_length"] = form.cleaned_data.get(
1323 |                 "min_length"
1324 |             )
1325 |         if "max_length" in form.fields:
1326 |             cfp.fields[self.field_key]["max_length"] = form.cleaned_data.get(
1327 |                 "max_length"
1328 |             )
1329 |         if "max" in form.fields:
1330 |             cfp.fields[self.field_key]["max"] = form.cleaned_data.get("max")
1331 |         if "min_number" in form.fields:
1332 |             cfp.fields[self.field_key]["min"] = form.cleaned_data.get("min_number")
1333 |         if "max_number" in form.fields:
1334 |             cfp.fields[self.field_key]["max"] = form.cleaned_data.get("max_number")
1335 | 
1336 |         cfp.save()
1337 | 
1338 |         label = serialize_i18n(form.cleaned_data.get("label", ""))
1339 |         help_text = serialize_i18n(form.cleaned_data.get("help_text", ""))
1340 |         self.flow.update_field_config(self.step_id, self.field_key, label, help_text)
1341 | 
1342 |         ctx = self.get_step_context(self.step_id)
1343 |         response = render(request, "orga/cfp/editor.html#step-content-inner", ctx)
1344 |         response["HX-Trigger"] = "closeModal"
1345 |         return response
