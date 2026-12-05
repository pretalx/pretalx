  13 | def collect_signal(signal, kwargs):
  14 |     result = []
  15 |     for _, response in signal.send_robust(**kwargs):
  16 |         if isinstance(response, list):
  17 |             result += [r for r in response if not isinstance(r, Exception)]
  18 |         elif not isinstance(response, Exception):
  19 |             result.append(response)
  20 |     return result
