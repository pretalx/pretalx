  89 |     def get_extra_intro(self):
  90 |         intro = ""
  91 |         if self.celery_args and len(self.celery_args) == 2:
  92 |             cargs, ckwargs = self.celery_args
  93 |             if cargs and hasattr(cargs, "__iter__"):
  94 |                 cargs = ", ".join(cargs)
  95 |             if cargs:
  96 |                 intro += f"\nTask args: {cargs}"
  97 |             if ckwargs:
  98 |                 intro += f"\nTask kwargs: {ckwargs}"
  99 |         return intro
