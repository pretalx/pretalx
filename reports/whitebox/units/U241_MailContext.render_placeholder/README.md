# U241 · `MailContext.render_placeholder`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/mail/domain/context.py`](../../../../src/pretalx/mail/domain/context.py) dòng 54–67 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 7 nút, E = 7 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 7 − 7 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_U241_MailContext_render_placeholder.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U241_MailContext_render_placeholder.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
54      def render_placeholder(self, placeholder):
55          identifier = placeholder.identifier
56          if identifier in self.cache:
57              return self.cache[identifier]
58          try:
59              value = placeholder.render(self.context_args)
60          except (FieldFetchBlocked, DatabaseError):
61              raise
62          except Exception as e:
63              raise MailPlaceholderError(
64                  f"Placeholder {identifier!r} raised {type(e).__name__}: {e!s}"
65              ) from e
66          self.cache[identifier] = value
67          return value
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L55–56: if identifier in self.cache"}
  B2["L57: return self.cache[identifier]"]
  B3["L58–67: try: … return value"]
  B4["L60–61: except (FieldFetchBlocked, Da… … raise"]
  B5["L62–63: except Exception as e: … raise MailPlaceholderError("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> EXIT
  B4 --> EXIT
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L56→L57 (Đúng) | U241-WB-01 |
| 2 | L56→L58 (Sai) | U241-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U241-WB-01 | Kịch bản dựng trong test: mail context render placeholder caches value | assert first == "hi Ada"; assert second == "hi Ada"; assert calls == [{"name": "Ada"}] | L56→L57 (Đúng); L56→L58 (Sai) | Pass |

Test tương ứng (pytest node id):

- U241-WB-01: `Unit/bo_test_c2/test_U241_MailContext_render_placeholder.py::test_mail_context_render_placeholder_caches_value`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
