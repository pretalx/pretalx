# U232 · `drop_sensitive_keys`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/models/mixins.py`](../../../../src/pretalx/common/models/mixins.py) dòng 29–36 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_common_models_mixins_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_models_mixins_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
29  def drop_sensitive_keys(data):
30      if isinstance(data, dict):
31          return {
32              key: drop_sensitive_keys(value)
33              for key, value in data.items()
34              if not is_sensitive_key(key)
35          }
36      return data
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L30: if isinstance(data, dict)"}
  B2["L31: return {"]
  B3["L36: return data"]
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
| 1 | L30→L31 (Đúng) | U232-WB-01 |
| 2 | L30→L36 (Sai) | U232-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U232-WB-01 | Kịch bản dựng trong test: recursively strips sensitive dict keys | assert drop_sensitive_keys(payload) == { "name": "Alice", "nested": {"role": "speaker"}, "tags": ["a", "b"], } | L30→L31 (Đúng); L30→L36 (Sai) | Pass |

Test tương ứng (pytest node id):

- U232-WB-01: `Unit/whitebox/test_common_models_mixins_units.py::test_drop_sensitive_keys_recursively_strips_sensitive_dict_keys`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
