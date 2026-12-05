  50 |     @transaction.atomic
  51 |     def dispatch(self, request, *args, **kwargs):
  52 |         self.event = self.request.event
  53 |         request.access_code = None
  54 |         if access_code := request.GET.get("access_code"):
  55 |             access_code = request.event.submitter_access_codes.filter(
  56 |                 code__iexact=access_code
  57 |             ).first()
  58 |             if access_code and access_code.is_valid:
  59 |                 request.access_code = access_code
  60 |         if (
  61 |             not request.access_code
  62 |             and not request.event.cfp.is_open_without_access_code
  63 |         ):
  64 |             messages.error(request, _("Proposals are closed"))
  65 |             return redirect(
  66 |                 reverse("cfp:event.start", kwargs={"event": request.event.slug})
  67 |             )
  68 |         if limit_message := submission_limit_message(request.event, request.user):
  69 |             messages.error(request, limit_message)
  70 |             return redirect(request.event.urls.user_submissions)
  71 |         step = None
  72 |         for step in request.event.cfp_flow.steps:
  73 |             if not step.is_applicable(request):
  74 |                 continue
  75 |             if step.identifier == kwargs["step"]:
  76 |                 break
  77 |             step.is_before = True
  78 |             step.resolved_url = step.get_step_url(request)
  79 |         if getattr(step, "is_before", False):  # The current step URL is incorrect
  80 |             raise Http404
  81 |         handler = getattr(step, request.method.lower(), self.http_method_not_allowed)
  82 |         result = handler(request)
  83 | 
  84 |         if request.method == "POST" and (
  85 |             request.POST.get("action", "submit") == "draft"
  86 |             or (step.identifier == "user" and request.GET.get("draft") == "1")
  87 |         ):
  88 |             # Check if the current step is valid before saving as draft
  89 |             # If the form is invalid, the handler already displayed errors and returned
  90 |             # the form page, so we should return that result instead of trying to save
  91 |             step.request = request
  92 |             if not step.is_completed(request):
  93 |                 # Form is invalid, return the error page that was already rendered by the handler
  94 |                 return result
  95 |             return self.done(
  96 |                 request,
  97 |                 draft=True,
  98 |                 steps=[
  99 |                     step
 100 |                     for step in request.event.cfp_flow.steps
 101 |                     if getattr(step, "is_before", False)
 102 |                     or step.identifier == kwargs["step"]
 103 |                     or step.identifier == "user"
 104 |                 ],
 105 |             )
 106 |         if request.method == "GET" or (
 107 |             step.get_next_applicable(request) or not step.is_completed(request)
 108 |         ):
 109 |             if result and (csp_change := step.get_csp_update(request)):
 110 |                 result._csp_update = csp_change  # noqa: SLF001 -- django-csp convention
 111 |             return result
 112 |         return self.done(request)
