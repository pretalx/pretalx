  27 | def _scan_markdown_state(text, state):
  28 |     for index, char in enumerate(text):
  29 |         if char == "\n":
  30 |             state = _STATE_TEXT
  31 |         elif state == _STATE_CODE:
  32 |             if char == "`":
  33 |                 state = _STATE_TEXT
  34 |         elif state == _STATE_LINK_TARGET:
  35 |             if char == ")":
  36 |                 state = _STATE_TEXT
  37 |         elif char == "`":
  38 |             state = _STATE_CODE
  39 |         elif char == "(" and index and text[index - 1] == "]":
  40 |             state = _STATE_LINK_TARGET
  41 |     return state
