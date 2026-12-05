# V2-171 · `delivery_text` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/domain/render.py` (dòng 198–207)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_171_delivery_text.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-171-BB-06 | Biên | `signature`: độ dài 0 (`""`) | Không có | `mail(text="Hi", event=Event(signature=""))` | `"Hi"` | Đúng như kết quả mong đợi | Pass |
| V2-171-BB-07 | Cận biên | `signature`: độ dài 1 (`"a"`) | Không có | `mail(text="Hi", event=Event(signature="a"))` | `"Hi\n-- \na"` | Đúng như kết quả mong đợi | Pass |
| V2-171-BB-08 | Cận biên | `signature`: tiền tố `"--"` (2 ký tự, thiếu dấu cách cuối) | Không có | `mail(text="Hi", event=Event(signature="--"))` | `"Hi\n-- \n--"` | Đúng như kết quả mong đợi | Pass |
| V2-171-BB-09 | Biên | `signature`: tiền tố `"-- "` (3 ký tự, nhưng `.strip()` xóa dấu cách cuối nên `startswith("-- ")` là `False`) | Không có | `mail(text="Hi", event=Event(signature="-- "))` | `"Hi\n-- \n-- "` | Đúng như kết quả mong đợi | Pass |
| V2-171-BB-10 | Cận biên | `signature`: `"-- x"` (4 ký tự, sau `.strip()` bắt đầu bằng `"-- "`) | Không có | `mail(text="Hi", event=Event(signature="-- x"))` | `"Hi\n-- x"` | Đúng như kết quả mong đợi | Pass |
