# U152 · `FunctionOrderMixin.__init__`

**Đã phủ đủ C2: 12/12 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/columns.py`](../../../../src/pretalx/common/tables/columns.py) dòng 62–85 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 17 nút, E = 22 cạnh |
| V(G) = số quyết định + 1 | 6 + 1 = 7 (= E − N + 2 = 22 − 17 + 2) |
| Nhánh C2 | 12/12 |
| Số test case | 3 |
| File test | [`test_U152_FunctionOrderMixin___init.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U152_FunctionOrderMixin___init.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
62      def __init__(self, *args, order_by=None, **kwargs):
63          self.order_function_lookup = {}
64          if isinstance(order_by, dict):
65              self.order_function_lookup = dict(order_by)
66              order_by = list(order_by)
67          elif order_by:
68              if not isinstance(order_by, (list, tuple)):
69                  order_by = (order_by,)
70              plain_order_by = []
71              for key in order_by:
72                  if isinstance(key, str):
73                      plain_order_by.append(key)
74                      continue
75  
76                  lookup = key
77                  while isinstance(lookup.source_expressions[0], Transform):
78                      lookup = lookup.source_expressions[0]
79  
80                  plain_field = lookup.source_expressions[0].name
81                  self.order_function_lookup[plain_field] = key
82                  plain_order_by.append(plain_field)
83              order_by = plain_order_by
84  
85          super().__init__(*args, order_by=order_by, **kwargs)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L63–64: if isinstance(order_by, dict)"}
  B2["L65–66: self.order_function_lookup = … … order_by = list(order_by)"]
  B3{"L67: if order_by"}
  B4{"L68: if not isinstance(order_by, (list, tuple))"}
  B5["L69: order_by = (order_by,)"]
  B6["L70: plain_order_by = []"]
  B7{"L71: for key in order_by"}
  B8{"L72: if isinstance(key, str)"}
  B9["L73–74: plain_order_by.append(key) … continue"]
  B10["L76: lookup = key"]
  B11{"L77: while isinstance(lookup.source_expressions[0], Transform)"}
  B12["L78: lookup = lookup.source_expressions[0]"]
  B13["L80–82: plain_field = lookup.source_e… … plain_order_by.append(plain_f…"]
  B14["L83: order_by = plain_order_by"]
  B15["L85: super().__init__(*args, order_by=order_by, **kwargs)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B15
  B3 -- Đúng --> B4
  B3 -- Sai --> B15
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> B6
  B6 --> B7
  B7 -- lặp --> B8
  B7 -- thoát vòng lặp --> B14
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B7
  B10 --> B11
  B11 -- Đúng --> B12
  B11 -- Sai --> B13
  B12 --> B11
  B13 --> B7
  B14 --> B15
  B15 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L64→L65 (Đúng) | U152-WB-02 |
| 2 | L64→L67 (Sai) | U152-WB-01, U152-WB-03 |
| 3 | L67→L68 (Đúng) | U152-WB-01 |
| 4 | L67→L85 (Sai) | U152-WB-03 |
| 5 | L68→L69 (Đúng) | U152-WB-01 |
| 6 | L68→L70 (Sai) | U152-WB-01 |
| 7 | L71→L72 (lặp) | U152-WB-01 |
| 8 | L71→L83 (thoát vòng lặp) | U152-WB-01 |
| 9 | L72→L73 (Đúng) | U152-WB-01 |
| 10 | L72→L76 (Sai) | U152-WB-01 |
| 11 | L77→L78 (Đúng) | U152-WB-01 |
| 12 | L77→L80 (Sai) | U152-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U152-WB-01 | Kịch bản dựng trong test: function order mixin init with single string and expressions | assert col_single.order_function_lookup == {}; assert col_single.super_order_by == ["title"]; assert col_mixed.order_function_lookup == { "speaker": expr, "code": plain_expr, }; … (+1 assert) | L64→L67 (Sai); L67→L68 (Đúng); L68→L69 (Đúng); L68→L70 (Sai); L71→L72 (lặp); L71→L83 (thoát vòng lặp); L72→L73 (Đúng); L72→L76 (Sai); L77→L78 (Đúng); L77→L80 (Sai) | Pass |
| U152-WB-02 | Kịch bản dựng trong test: function order mixin init with dict | assert col.order_function_lookup == {"name": expr}; assert col.super_order_by == ["name"] | L64→L65 (Đúng) | Pass |
| U152-WB-03 | Kịch bản dựng trong test: function order mixin init with none | assert col.order_function_lookup == {}; assert col.super_order_by is None | L64→L67 (Sai); L67→L85 (Sai) | Pass |

Test tương ứng (pytest node id):

- U152-WB-01: `Unit/bo_test_c2/test_U152_FunctionOrderMixin___init.py::test_function_order_mixin_init_with_single_string_and_expressions`
- U152-WB-02: `Unit/bo_test_c2/test_U152_FunctionOrderMixin___init.py::test_function_order_mixin_init_with_dict`
- U152-WB-03: `Unit/bo_test_c2/test_U152_FunctionOrderMixin___init.py::test_function_order_mixin_init_with_none`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
