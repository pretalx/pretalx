# U073 · `LogMixin.get_instance_data`

**Đã phủ đủ C2: 10/10 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/models/mixins.py`](../../../../src/pretalx/common/models/mixins.py) dòng 128–169 |
| Độ phức tạp Radon (CC) | 12 |
| CFG | N = 14 nút, E = 18 cạnh |
| V(G) = số quyết định + 1 | 5 + 1 = 6 (= E − N + 2 = 18 − 14 + 2) |
| Nhánh C2 | 10/10 |
| Số test case | 1 |
| File test | [`test_U073_LogMixin_get_instance_data.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U073_LogMixin_get_instance_data.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
128      def get_instance_data(self):
129          """Get a dictionary of field values for this instance.
130  
131          Used for change tracking in log_action. Excludes auto-updated
132          fields like timestamps and sensitive data.
133          Does not handle many-to-many fields.
134          """
135          excluded_fields = {
136              "created",
137              "updated",
138              "is_active",
139              "last_login",
140              "user",
141              "event",
142              "code",
143          }
144          data = {}
145  
146          for field in self._meta.fields:
147              if (
148                  field.name in excluded_fields
149                  or field.name in SENSITIVE_KEYS
150                  or "thumbnail" in field.name
151                  or getattr(field, "auto_now", False)
152                  or getattr(field, "auto_now_add", False)
153              ):
154                  continue
155  
156              if isinstance(field, models.ForeignKey):
157                  data[field.name] = getattr(self, field.attname, None)
158                  continue
159  
160              value = getattr(self, field.name, None)
161  
162              match field:
163                  case models.FileField():
164                      data[field.name] = value.name if value else None
165                  case models.UUIDField():
166                      data[field.name] = str(value) if value else None
167                  case _:
168                      data[field.name] = serialize_log_value(value)
169          return data
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L135–144: excluded_fields = { … data = {}"]
  B2{"L146: for field in self._meta.fields"}
  B3{"L147: if field.name in excluded_fields or field.name in SENSITIVE…"}
  B4["L154: continue"]
  B5{"L156: if isinstance(field, models.ForeignKey)"}
  B6["L157–158: data[field.name] = getattr(se… … continue"]
  B7{"L160–163: case models.FileField()"}
  B8["L164: data[field.name] = value.name if value else None"]
  B9{"L165: case models.UUIDField()"}
  B10["L166: data[field.name] = str(value) if value else None"]
  B11["L167–168: case _: … data[field.name] = serialize_…"]
  B12["L169: return data"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B12
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B2
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B2
  B7 -- khớp --> B8
  B7 -- không khớp --> B9
  B8 --> B2
  B9 -- khớp --> B10
  B9 -- không khớp --> B11
  B10 --> B2
  B11 --> B2
  B12 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L146→L147 (lặp) | U073-WB-01 |
| 2 | L146→L169 (thoát vòng lặp) | U073-WB-01 |
| 3 | L147→L154 (Đúng) | U073-WB-01 |
| 4 | L147→L156 (Sai) | U073-WB-01 |
| 5 | L156→L157 (Đúng) | U073-WB-01 |
| 6 | L156→L160 (Sai) | U073-WB-01 |
| 7 | L163→L164 (khớp) | U073-WB-01 |
| 8 | L163→L165 (không khớp) | U073-WB-01 |
| 9 | L165→L166 (khớp) | U073-WB-01 |
| 10 | L165→L167 (không khớp) | U073-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U073-WB-01 | Kịch bản dựng trong test: handles exclusions fk file uuid and scalar fields | assert obj.get_instance_data() == { "submission": 42, "attachment": "uploads/test.pdf", "empty_file": None, "uid": str(uid), "empty_uid": None, "title": "Keynote", } | L146→L147 (lặp); L146→L169 (thoát vòng lặp); L147→L154 (Đúng); L147→L156 (Sai); L156→L157 (Đúng); L156→L160 (Sai); L163→L164 (khớp); L163→L165 (không khớp); L165→L166 (khớp); L165→L167 (không khớp) | Pass |

Test tương ứng (pytest node id):

- U073-WB-01: `Unit/bo_test_c2/test_U073_LogMixin_get_instance_data.py::test_get_instance_data_handles_exclusions_fk_file_uuid_and_scalar_fields`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
