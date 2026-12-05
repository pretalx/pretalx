# U173 · `UserEventPreferences._retrieve_parent`

**Đã phủ đủ C2: 10/10 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/person/models/preferences.py`](../../../../src/pretalx/person/models/preferences.py) dòng 46–71 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 14 nút, E = 18 cạnh |
| V(G) = số quyết định + 1 | 5 + 1 = 6 (= E − N + 2 = 18 − 14 + 2) |
| Nhánh C2 | 10/10 |
| Số test case | 4 |
| File test | [`test_U173_UserEventPreferences__retrieve_parent.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U173_UserEventPreferences__retrieve_parent.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
46      def _retrieve_parent(self, path, create=False):
47          """Retrieve the parent dictionary for a given dotted path.
48  
49          Returns (parent_dict, final_key) tuple.
50          If create=True, intermediate dicts will be created.
51          Raises TypeError if encountering non-dict intermediate values when create=True.
52          """
53          keys = path.split(".")
54          value = self.preferences
55  
56          for i, key in enumerate(keys[:-1]):
57              if key in value and type(value[key]) is dict:
58                  value = value[key]
59              elif key in value:
60                  if create:
61                      err_path = ".".join(keys[: i + 1])
62                      raise TypeError(
63                          f"Key '{err_path}' is a leaf node; cannot assign new keys"
64                      )
65                  return None, keys[-1]
66              elif create:
67                  value = value.setdefault(key, {})
68              else:
69                  return None, keys[-1]
70  
71          return value, keys[-1]
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L53–54: keys = path.split(#quot;.#quo… … value = self.preferences"]
  B2{"L56: for (i, key) in enumerate(keys[:-1])"}
  B3{"L57: if key in value and type(value[key]) is dict"}
  B4["L58: value = value[key]"]
  B5{"L59: if key in value"}
  B6{"L60: if create"}
  B7["L61–62: err_path = #quot;.#quot;.join… … raise TypeError("]
  B8["L65: return None, keys[-1]"]
  B9{"L66: if create"}
  B10["L67: value = value.setdefault(key, {})"]
  B11["L69: return None, keys[-1]"]
  B12["L71: return value, keys[-1]"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B12
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B2
  B5 -- Đúng --> B6
  B5 -- Sai --> B9
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> EXIT
  B8 --> EXIT
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> B2
  B11 --> EXIT
  B12 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L56→L57 (lặp) | U173-WB-01, U173-WB-03, U173-WB-04, U173-WB-02 |
| 2 | L56→L71 (thoát vòng lặp) | U173-WB-01 |
| 3 | L57→L58 (Đúng) | U173-WB-02 |
| 4 | L57→L59 (Sai) | U173-WB-01, U173-WB-03, U173-WB-04, U173-WB-02 |
| 5 | L59→L60 (Đúng) | U173-WB-03, U173-WB-02 |
| 6 | L59→L66 (Sai) | U173-WB-01, U173-WB-04 |
| 7 | L60→L61 (Đúng) | U173-WB-02 |
| 8 | L60→L65 (Sai) | U173-WB-03 |
| 9 | L66→L67 (Đúng) | U173-WB-01 |
| 10 | L66→L69 (Sai) | U173-WB-04 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U173-WB-01 | Kịch bản dựng trong test: creates missing intermediate dicts when create true | assert parent is data["a"]["b"]; assert key == "c" | L56→L57 (lặp); L56→L71 (thoát vòng lặp); L57→L59 (Sai); L59→L66 (Sai); L66→L67 (Đúng) | Pass |
| U173-WB-02 | Kịch bản dựng trong test: raises type error for leaf node with create | ném TypeError | L56→L57 (lặp); L57→L58 (Đúng); L57→L59 (Sai); L59→L60 (Đúng); L60→L61 (Đúng) | Pass |
| U173-WB-03 | Kịch bản dựng trong test: returns none for leaf node without create | assert parent is None; assert key == "b" | L56→L57 (lặp); L57→L59 (Sai); L59→L60 (Đúng); L60→L65 (Sai) | Pass |
| U173-WB-04 | Kịch bản dựng trong test: returns none for missing intermediate without create | assert parent is None; assert key == "c" | L56→L57 (lặp); L57→L59 (Sai); L59→L66 (Sai); L66→L69 (Sai) | Pass |

Test tương ứng (pytest node id):

- U173-WB-01: `Unit/bo_test_c2/test_U173_UserEventPreferences__retrieve_parent.py::test_retrieve_parent_creates_missing_intermediate_dicts_when_create_true`
- U173-WB-02: `Unit/bo_test_c2/test_U173_UserEventPreferences__retrieve_parent.py::test_retrieve_parent_raises_type_error_for_leaf_node_with_create`
- U173-WB-03: `Unit/bo_test_c2/test_U173_UserEventPreferences__retrieve_parent.py::test_retrieve_parent_returns_none_for_leaf_node_without_create`
- U173-WB-04: `Unit/bo_test_c2/test_U173_UserEventPreferences__retrieve_parent.py::test_retrieve_parent_returns_none_for_missing_intermediate_without_create`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
