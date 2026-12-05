  91 |     def send_robust(self, sender, **named) -> list[tuple[Callable, Any]]:
  92 |         """Send signal from sender to all connected receivers that belong to
  93 |         plugins enabled for the given Event. If a receiver raises an Exception,
  94 |         it is returned as the response instead of propagating.
  95 | 
  96 |         sender is required to be an instance of
  97 |         ``pretalx.event.models.Event``.
  98 |         """
  99 |         from pretalx.event.models import Event  # noqa: PLC0415 -- leaf
 100 | 
 101 |         if sender and not isinstance(sender, Event):
 102 |             raise ValueError("Sender needs to be an event.")
 103 | 
 104 |         responses = []
 105 |         if (
 106 |             not self.receivers
 107 |             or self.sender_receivers_cache.get(sender) is NO_RECEIVERS
 108 |         ):
 109 |             return []
 110 | 
 111 |         if not app_cache:
 112 |             _populate_app_cache()
 113 | 
 114 |         for receiver in self.get_live_receivers(sender):
 115 |             if self._is_active(sender, receiver):
 116 |                 try:
 117 |                     response = receiver(signal=self, sender=sender, **named)
 118 |                 except Exception as err:  # noqa: BLE001 -- signal handlers must not propagate unexpected exceptions
 119 |                     responses.append((receiver, err))
 120 |                 else:
 121 |                     responses.append((receiver, response))
 122 |         return sorted(
 123 |             responses,
 124 |             key=lambda response: (response[0].__module__, response[0].__name__),
 125 |         )
