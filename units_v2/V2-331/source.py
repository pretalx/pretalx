 776 |     def get_form_kwargs(self):
 777 |         kwargs = super().get_form_kwargs()
 778 |         if (track := self.request.GET.get("track")) and (
 779 |             track := self.request.event.tracks.filter(pk=track).first()
 780 |         ):
 781 |             kwargs["initial"] = kwargs.get("initial", {})
 782 |             kwargs["initial"]["tracks"] = [track]
 783 |         return kwargs
