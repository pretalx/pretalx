# U121 · `filter_recipients`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/mail/domain/smtp.py`](../../../../src/pretalx/mail/domain/smtp.py) dòng 79–99 |
| Độ phức tạp Radon (CC) | 9 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 1 |
| File test | [`test_U121_filter_recipients.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U121_filter_recipients.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
79  def filter_recipients(to):
80      """Normalize ``to`` into a list and drop empty / debug-domain addresses.
81  
82      Debug domains (localhost, example.org, example.com) are kept in DEBUG mode
83      or when the locmem test backend is active, so dev / CI flows still observe
84      the messages.
85      """
86      if isinstance(to, str):
87          to = [to]
88      to = [addr for addr in to if addr]
89      if (
90          not settings.DEBUG
91          and settings.MAILERS.get("default", {}).get("BACKEND")
92          != "django.core.mail.backends.locmem.EmailBackend"
93      ):
94          to = [
95              addr
96              for addr in to
97              if not any(addr.endswith(domain) for domain in DEBUG_DOMAINS)
98          ]
99      return to
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L86: if isinstance(to, str)"}
  B2["L87: to = [to]"]
  B3{"L88–89: if not settings.DEBUG and settings.MAILERS.get('default', {…"}
  B4["L94: to = ["]
  B5["L99: return to"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L86→L87 (Đúng) | U121-WB-01 |
| 2 | L86→L88 (Sai) | U121-WB-01 |
| 3 | L89→L94 (Đúng) | U121-WB-01 |
| 4 | L89→L99 (Sai) | U121-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U121-WB-01 | Kịch bản dựng trong test: handles str empties and debug modes | assert filter_recipients("a@example.org") == ["a@example.org"]; assert filter_recipients(["", "a@localhost", "b@real.org"]) == [ "a@localhost", "b@real.org", ]; assert filter_recipients(["", "a@localhost", "b@example.com", "c@real.org"]) == [ "c@real.org" ] | L86→L87 (Đúng); L86→L88 (Sai); L89→L94 (Đúng); L89→L99 (Sai) | Pass |

Test tương ứng (pytest node id):

- U121-WB-01: `Unit/bo_test_c2/test_U121_filter_recipients.py::test_filter_recipients_handles_str_empties_and_debug_modes`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
