  45 |     def __init__(self, event):
  46 |         self.event = event
  47 |         data = event.cfp.settings["flow"]
  48 |         self.config = self.get_config(data)
  49 | 
  50 |         steps = [step(event=event) for step in DEFAULT_STEPS]
  51 |         for __, response in cfp_steps.send_robust(self.event):
  52 |             if isinstance(response, Exception):
  53 |                 LOGGER.warning(str(response))
  54 |                 continue
  55 |             steps.extend(step_class(event=event) for step_class in response)
  56 |         steps = sorted(steps, key=lambda step: step.priority)
  57 |         self.steps_dict = OrderedDict()
  58 |         for step in steps:
  59 |             self.steps_dict[step.identifier] = step
  60 |         previous_step = None
  61 |         for step in steps:
  62 |             step._previous = previous_step  # noqa: SLF001  -- building linked list within same module
  63 |             if previous_step:
  64 |                 previous_step._next = step  # noqa: SLF001  -- building linked list within same module
  65 |             previous_step = step
