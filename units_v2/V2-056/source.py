  60 |     def send(self, sender, **named) -> list[tuple[Callable, Any]]:
  61 |         """Send signal from sender to all connected receivers that belong to
  62 |         plugins enabled for the given Event.
  63 | 
  64 |         sender is required to be an instance of
  65 |         ``pretalx.event.models.Event``.
  66 |         """
  67 |         from pretalx.event.models import Event  # noqa: PLC0415 -- leaf
  68 | 
  69 |         if sender and not isinstance(sender, Event):
  70 |             raise ValueError("Sender needs to be an event.")
  71 | 
  72 |         responses = []
  73 |         if (
  74 |             not self.receivers
  75 |             or self.sender_receivers_cache.get(sender) is NO_RECEIVERS
  76 |         ):
  77 |             return responses
  78 | 
  79 |         if not app_cache:
  80 |             _populate_app_cache()
  81 | 
  82 |         for receiver in self.get_live_receivers(sender):
  83 |             if self._is_active(sender, receiver):
  84 |                 response = receiver(signal=self, sender=sender, **named)
  85 |                 responses.append((receiver, response))
  86 |         return sorted(
  87 |             responses,
  88 |             key=lambda response: (response[0].__module__, response[0].__name__),
  89 |         )
