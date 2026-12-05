  29 | def prompt_nonempty(prompt):
  30 |     result = input(prompt).strip()
  31 |     while not result:
  32 |         result = input("This value is required, please enter some value to proceed: ")
  33 |     return result
