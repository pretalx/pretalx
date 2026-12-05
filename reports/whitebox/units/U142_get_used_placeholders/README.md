# U142 · `get_used_placeholders`

**Đã phủ đủ C2: 10/10 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/mail/domain/placeholders.py`](../../../../src/pretalx/mail/domain/placeholders.py) dòng 372–384 |
| Độ phức tạp Radon (CC) | 8 |
| CFG | N = 14 nút, E = 18 cạnh |
| V(G) = số quyết định + 1 | 5 + 1 = 6 (= E − N + 2 = 18 − 14 + 2) |
| Nhánh C2 | 10/10 |
| Số test case | 3 |
| File test | [`test_mail_domain_placeholders_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_mail_domain_placeholders_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
372  def get_used_placeholders(text):
373      if not text:
374          return set()
375      if isinstance(text, str):
376          return {element[1] for element in string.Formatter().parse(text) if element[1]}
377      if getattr(text, "data", None):
378          return get_used_placeholders(text.data)
379      if isinstance(text, dict):
380          placeholders = set()
381          for lang in text.values():
382              placeholders |= get_used_placeholders(lang)
383          return placeholders
384      return set()
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L373: if not text"}
  B2["L374: return set()"]
  B3{"L375: if isinstance(text, str)"}
  B4["L376: return {element[1] for element in string.Formatter().parse(…"]
  B5{"L377: if getattr(text, 'data', None)"}
  B6["L378: return get_used_placeholders(text.data)"]
  B7{"L379: if isinstance(text, dict)"}
  B8["L380: placeholders = set()"]
  B9{"L381: for lang in text.values()"}
  B10["L382: placeholders |= get_used_placeholders(lang)"]
  B11["L383: return placeholders"]
  B12["L384: return set()"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> EXIT
  B7 -- Đúng --> B8
  B7 -- Sai --> B12
  B8 --> B9
  B9 -- lặp --> B10
  B9 -- thoát vòng lặp --> B11
  B10 --> B9
  B11 --> EXIT
  B12 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L373→L374 (Đúng) | U142-WB-02 |
| 2 | L373→L375 (Sai) | U142-WB-03, U142-WB-01 |
| 3 | L375→L376 (Đúng) | U142-WB-01 |
| 4 | L375→L377 (Sai) | U142-WB-03, U142-WB-01 |
| 5 | L377→L378 (Đúng) | U142-WB-01 |
| 6 | L377→L379 (Sai) | U142-WB-03, U142-WB-01 |
| 7 | L379→L380 (Đúng) | U142-WB-01 |
| 8 | L379→L384 (Sai) | U142-WB-03 |
| 9 | L381→L382 (lặp) | U142-WB-01 |
| 10 | L381→L383 (thoát vòng lặp) | U142-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U142-WB-01 | text=namespace(data={'en': 'Hi {a}', 'de': 'Hallo {b}'}) | expected={'a', 'b'} ¦ assert get_used_placeholders(text) == expected | L373→L375 (Sai); L375→L376 (Đúng); L375→L377 (Sai); L377→L378 (Đúng); L377→L379 (Sai); L379→L380 (Đúng); L381→L382 (lặp); L381→L383 (thoát vòng lặp) | Pass |
| U142-WB-02 | text='' | expected=set() ¦ assert get_used_placeholders(text) == expected | L373→L374 (Đúng) | Pass |
| U142-WB-03 | text=12345 | expected=set() ¦ assert get_used_placeholders(text) == expected | L373→L375 (Sai); L375→L377 (Sai); L377→L379 (Sai); L379→L384 (Sai) | Pass |

Test tương ứng (pytest node id):

- U142-WB-01: `Unit/whitebox/test_mail_domain_placeholders_units.py::test_get_used_placeholders[text5-expected5]`
- U142-WB-02: `Unit/whitebox/test_mail_domain_placeholders_units.py::test_get_used_placeholders[-expected1]`
- U142-WB-03: `Unit/whitebox/test_mail_domain_placeholders_units.py::test_get_used_placeholders[12345-expected7]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
