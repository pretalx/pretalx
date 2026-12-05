 106 |     def get_resource_formset(self, submission, from_storage=False):
 107 |         if not self._resources_enabled:
 108 |             return None
 109 |         queryset = submission.resources.all() if submission else Resource.objects.none()
 110 |         formset_class = modelformset_factory(
 111 |             Resource, form=ResourceForm, can_delete=True, extra=0
 112 |         )
 113 |         if self.request.method == "POST" and not from_storage:
 114 |             # Merge stored session files for resources that weren't re-uploaded
 115 |             files = self.request.FILES.copy()
 116 |             for key, value in self._get_stored_resource_files().items():
 117 |                 if key not in files:
 118 |                     files[key] = value
 119 |             return formset_class(
 120 |                 data=self.request.POST,
 121 |                 files=files,
 122 |                 queryset=queryset,
 123 |                 prefix="resource",
 124 |             )
 125 |         stored = self.cfp_session.get("data", {}).get("info__resources", {})
 126 |         if stored:
 127 |             data = QueryDict(mutable=True)
 128 |             data.update(stored)
 129 |             return formset_class(
 130 |                 data=data, files=self.get_files(), queryset=queryset, prefix="resource"
 131 |             )
 132 |         return formset_class(queryset=queryset, prefix="resource")
