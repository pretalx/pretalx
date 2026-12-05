# U280 · `LargeResultSetPaginator.page`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/views/pagination.py`](../../../../src/pretalx/common/views/pagination.py) dòng 56–63 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U280_LargeResultSetPaginator_page.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U280_LargeResultSetPaginator_page.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
56      def page(self, number):
57          number = self.validate_number(number)
58          bottom = (number - 1) * self.per_page
59          objects = list(self.object_list[bottom : bottom + self.per_page + 1])
60          if not objects and number > 1:
61              raise EmptyPage(self.error_messages["no_results"])
62          has_next = len(objects) > self.per_page
63          return self._get_page(objects[: self.per_page], number, self, has_next=has_next)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L57–60: if not objects and number #gt; 1"}
  B2["L61: raise EmptyPage(self.error_messages[#quot;no_results#quot;])"]
  B3["L62–63: has_next = len(objects) #gt; … … return self._get_page(objects…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L60→L61 (Đúng) | U280-WB-02 |
| 2 | L60→L62 (Sai) | U280-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U280-WB-01 | Kịch bản dựng trong test: large result set paginator page empty first page allowed | assert list(page1.object_list) == []; assert page1.has_next() is False | L60→L62 (Sai) | Pass |
| U280-WB-02 | Kịch bản dựng trong test: large result set paginator page empty later page raises empty page | ném EmptyPage | L60→L61 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U280-WB-01: `Unit/bo_test_c2/test_U280_LargeResultSetPaginator_page.py::test_large_result_set_paginator_page_empty_first_page_allowed`
- U280-WB-02: `Unit/bo_test_c2/test_U280_LargeResultSetPaginator_page.py::test_large_result_set_paginator_page_empty_later_page_raises_empty_page`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
