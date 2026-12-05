 507 |     @cached_property
 508 |     def integer_uuid(self):
 509 |         # For import into Engelsystem, we need to somehow convert our submission code into an unique integer. Luckily,
 510 |         # codes can contain 34 different characters (including compatibility with frab imported data) and normally have
 511 |         # 6 charactes. Since log2(34 **6) == 30.52, that just fits in to a positive 32-bit signed integer (that
 512 |         # Engelsystem expects), if we do it correctly.
 513 |         charset = [
 514 |             *self.code_charset,
 515 |             "1",
 516 |             "2",
 517 |             "4",
 518 |             "5",
 519 |             "6",
 520 |             "0",
 521 |         ]  # compatibility with imported frab data
 522 |         base = len(charset)
 523 |         table = {char: cp for cp, char in enumerate(charset)}
 524 | 
 525 |         intval = 0
 526 |         for char in self.code:
 527 |             intval *= base
 528 |             intval += table[char]
 529 |         return intval
