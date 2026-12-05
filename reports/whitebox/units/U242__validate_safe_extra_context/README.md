# U242 · `_validate_safe_extra_context`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/mail/domain/context.py`](../../../../src/pretalx/mail/domain/context.py) dòng 124–139 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 7 nút, E = 9 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 9 − 7 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 2 |
| File test | [`test_U242_validate_safe_extra_context.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U242_validate_safe_extra_context.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
124  def _validate_safe_extra_context(safe_extra_context):
125      if not safe_extra_context:
126          return
127      for key, value in safe_extra_context.items():
128          if not isinstance(
129              value, (SafeString, EmailAlternativeString, UrlString, int, float, Decimal)
130          ):
131              raise TypeError(
132                  f"safe_extra_context[{key!r}] must be a SafeString "
133                  f"(e.g. via django.utils.safestring.mark_safe), a "
134                  f"EmailAlternativeString, a urlman UrlString "
135                  f"(e.g. obj.urls.foo), or a numeric type, got "
136                  f"{type(value).__name__!r}. Wrap internally-built "
137                  "values in mark_safe, or register a placeholder for "
138                  "user-controlled values."
139              )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L125: if not safe_extra_context"}
  B2["L126: return"]
  B3{"L127: for (key, value) in safe_extra_context.items()"}
  B4{"L128: if not isinstance(value, (SafeString, EmailAlternativeStrin…"}
  B5["L131: raise TypeError("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- lặp --> B4
  B3 -- thoát vòng lặp --> EXIT
  B4 -- Sai --> B3
  B4 -- Đúng --> B5
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L125→L126 (Đúng) | U242-WB-01 |
| 2 | L125→L127 (Sai) | U242-WB-02, U242-WB-01 |
| 3 | L127→L128 (lặp) | U242-WB-02, U242-WB-01 |
| 4 | L127→thoát hàm (thoát vòng lặp) | U242-WB-01 |
| 5 | L128→L127 (Sai) | U242-WB-01 |
| 6 | L128→L131 (Đúng) | U242-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U242-WB-01 | Kịch bản dựng trong test: accepts empty and allowed types | assert _validate_safe_extra_context(None) is None; assert _validate_safe_extra_context({}) is None | L125→L126 (Đúng); L125→L127 (Sai); L127→L128 (lặp); L127→thoát hàm (thoát vòng lặp); L128→L127 (Sai) | Pass |
| U242-WB-02 | bad_value=['list'] | ném TypeError | L125→L127 (Sai); L127→L128 (lặp); L128→L131 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U242-WB-01: `Unit/bo_test_c2/test_U242_validate_safe_extra_context.py::test_validate_safe_extra_context_accepts_empty_and_allowed_types`
- U242-WB-02: `Unit/bo_test_c2/test_U242_validate_safe_extra_context.py::test_validate_safe_extra_context_rejects_untrusted_types[bad_value1]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
