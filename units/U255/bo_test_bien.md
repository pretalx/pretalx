# U255 · `SubmissionCard.draw` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/interfaces/cards.py` (dòng 107–162)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U255_SubmissionCard_draw.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U255-BB-06 | Biên | title: len=200 (P1) | title='a'*200 | card.draw() | Paragraph title text = 'a'*200 không cắt | Đúng như kết quả mong đợi | Pass |
| U255-BB-07 | Biên | abstract: len=140 (P2) | abstract='b'*140 | card.draw() | Không cắt | Đúng như kết quả mong đợi | Pass |
| U255-BB-08 | Cận biên | title: len=201 (P2) | title='a'*201 | card.draw() | Paragraph title = 'a'*199 + '…' | Đúng như kết quả mong đợi | Pass |
| U255-BB-09 | Cận biên | title: len=199 (P1) | title='a'*199 | card.draw() | Không cắt | Đúng như kết quả mong đợi | Pass |
| U255-BB-10 | Cận biên | abstract: len=141 (P3) / 139 (P2) | abstract='b'*141 (và 'b'*139) | card.draw() | 141 -> 'b'*139+'…'; 139 -> giữ nguyên | Đúng như kết quả mong đợi | Pass |
| U255-BB-11 | Cận biên | notes: len=141 (P3) | notes='n'*141 | card.draw() | 'n'*139+'…' | Đúng như kết quả mong đợi | Pass |
