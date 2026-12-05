# U116 · `settings_snapshot`

**Đã phủ đủ C2: 8/8 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/log.py`](../../../../src/pretalx/common/log.py) dòng 152–174 |
| Độ phức tạp Radon (CC) | 9 |
| CFG | N = 12 nút, E = 15 cạnh |
| V(G) = số quyết định + 1 | 4 + 1 = 5 (= E − N + 2 = 15 − 12 + 2) |
| Nhánh C2 | 8/8 |
| Số test case | 1 |
| File test | [`test_U116_settings_snapshot.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U116_settings_snapshot.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
152  def settings_snapshot(obj, *forms):
153      data = obj.get_instance_data()
154      columns = {}
155      for key in settings_keys(*forms):
156          path, name = key.split(".", 1)
157          if path in data:
158              columns.setdefault(path, set()).add(name)
159              values = data[path] or {}
160              if name in values:
161                  data[key] = values[name]
162              else:
163                  data[key] = obj._meta.get_field(path).default().get(name)
164          else:
165              data[key] = serialize_setting_value(
166                  getattr(getattr(obj, path), name), obj.locales
167              )
168      for column, broken_out in columns.items():
169          data[column] = {
170              key: value
171              for key, value in (data[column] or {}).items()
172              if key not in broken_out
173          }
174      return data
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L153–154: data = obj.get_instance_data() … columns = {}"]
  B2{"L155: for key in settings_keys(*forms)"}
  B3{"L156–157: if path in data"}
  B4{"L158–160: if name in values"}
  B5["L161: data[key] = values[name]"]
  B6["L163: data[key] = obj._meta.get_field(path).default().get(name)"]
  B7["L165: data[key] = serialize_setting_value("]
  B8{"L168: for (column, broken_out) in columns.items()"}
  B9["L169: data[column] = {"]
  B10["L174: return data"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B8
  B3 -- Đúng --> B4
  B3 -- Sai --> B7
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> B2
  B6 --> B2
  B7 --> B2
  B8 -- lặp --> B9
  B8 -- thoát vòng lặp --> B10
  B9 --> B8
  B10 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L155→L156 (lặp) | U116-WB-01 |
| 2 | L155→L168 (thoát vòng lặp) | U116-WB-01 |
| 3 | L157→L158 (Đúng) | U116-WB-01 |
| 4 | L157→L165 (Sai) | U116-WB-01 |
| 5 | L160→L161 (Đúng) | U116-WB-01 |
| 6 | L160→L163 (Sai) | U116-WB-01 |
| 7 | L168→L169 (lặp) | U116-WB-01 |
| 8 | L168→L174 (thoát vòng lặp) | U116-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U116-WB-01 | Kịch bản dựng trong test: handles json defaults and hierarkey | assert snapshot["display_settings.existing"] == "dark"; assert snapshot["display_settings.missing"] == "default-val"; assert snapshot["empty_json.from_none"] == "none-default"; … (+3 assert) | L155→L156 (lặp); L155→L168 (thoát vòng lặp); L157→L158 (Đúng); L157→L165 (Sai); L160→L161 (Đúng); L160→L163 (Sai); L168→L169 (lặp); L168→L174 (thoát vòng lặp) | Pass |

Test tương ứng (pytest node id):

- U116-WB-01: `Unit/bo_test_c2/test_U116_settings_snapshot.py::test_settings_snapshot_handles_json_defaults_and_hierarkey`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
