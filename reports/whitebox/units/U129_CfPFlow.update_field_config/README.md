# U129 · `CfPFlow.update_field_config`

**Đã phủ đủ C2: 10/10 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/cfp/flow/flow.py`](../../../../src/pretalx/cfp/flow/flow.py) dòng 149–168 |
| Độ phức tạp Radon (CC) | 8 |
| CFG | N = 13 nút, E = 17 cạnh |
| V(G) = số quyết định + 1 | 5 + 1 = 6 (= E − N + 2 = 17 − 13 + 2) |
| Nhánh C2 | 10/10 |
| Số test case | 4 |
| File test | [`test_U129_CfPFlow_update_field_config.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U129_CfPFlow_update_field_config.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
149      def update_field_config(self, step_id, field_key, label=None, help_text=None):
150          config = self.config.copy()
151          self._ensure_step_config(config, step_id)
152          fields = config["steps"][step_id]["fields"]
153          field_config = next((f for f in fields if f.get("key") == field_key), None)
154  
155          if field_config:
156              if label:
157                  field_config["label"] = label
158              if help_text:
159                  field_config["help_text"] = help_text
160          else:
161              new_config = {"key": field_key}
162              if label:
163                  new_config["label"] = label
164              if help_text:
165                  new_config["help_text"] = help_text
166              fields.append(new_config)
167  
168          self.save_config(config)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L150–155: if field_config"}
  B2{"L156: if label"}
  B3["L157: field_config[#quot;label#quot;] = label"]
  B4{"L158: if help_text"}
  B5["L159: field_config[#quot;help_text#quot;] = help_text"]
  B6{"L161–162: if label"}
  B7["L163: new_config[#quot;label#quot;] = label"]
  B8{"L164: if help_text"}
  B9["L165: new_config[#quot;help_text#quot;] = help_text"]
  B10["L166: fields.append(new_config)"]
  B11["L168: self.save_config(config)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B6
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> B4
  B4 -- Đúng --> B5
  B4 -- Sai --> B11
  B5 --> B11
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> B8
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B10
  B10 --> B11
  B11 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L155→L156 (Đúng) | U129-WB-03, U129-WB-01 |
| 2 | L155→L161 (Sai) | U129-WB-02, U129-WB-04 |
| 3 | L156→L157 (Đúng) | U129-WB-01 |
| 4 | L156→L158 (Sai) | U129-WB-03 |
| 5 | L158→L159 (Đúng) | U129-WB-01 |
| 6 | L158→L168 (Sai) | U129-WB-03 |
| 7 | L162→L163 (Đúng) | U129-WB-02 |
| 8 | L162→L164 (Sai) | U129-WB-04 |
| 9 | L164→L165 (Đúng) | U129-WB-02 |
| 10 | L164→L166 (Sai) | U129-WB-04 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U129-WB-01 | initial_fields=[{'key': 'other', 'label': 'Other'}, {'key': 'title', 'label': 'Old'}]; label='New Title'; help_text='New Help' | expected_field={'key': 'title', 'label': 'New Title', 'help_text': 'New Help'} ¦ assert len(saved) == 1; assert saved[0]["steps"]["info"]["fields"][-1] == expected_field | L155→L156 (Đúng); L156→L157 (Đúng); L158→L159 (Đúng) | Pass |
| U129-WB-02 | initial_fields=[]; label='Created Label'; help_text='Created Help' | expected_field={'key': 'title', 'label': 'Created Label', 'help_text': 'Created Help'} ¦ assert len(saved) == 1; assert saved[0]["steps"]["info"]["fields"][-1] == expected_field | L155→L161 (Sai); L162→L163 (Đúng); L164→L165 (Đúng) | Pass |
| U129-WB-03 | initial_fields=[{'key': 'title', 'label': 'Old', 'help_text': 'Old Help'}]; label=None; help_text=None | expected_field={'key': 'title', 'label': 'Old', 'help_text': 'Old Help'} ¦ assert len(saved) == 1; assert saved[0]["steps"]["info"]["fields"][-1] == expected_field | L155→L156 (Đúng); L156→L158 (Sai); L158→L168 (Sai) | Pass |
| U129-WB-04 | initial_fields=[]; label=None; help_text=None | expected_field={'key': 'title'} ¦ assert len(saved) == 1; assert saved[0]["steps"]["info"]["fields"][-1] == expected_field | L155→L161 (Sai); L162→L164 (Sai); L164→L166 (Sai) | Pass |

Test tương ứng (pytest node id):

- U129-WB-01: `Unit/bo_test_c2/test_U129_CfPFlow_update_field_config.py::test_cfp_flow_update_field_config_branches[initial_fields0-New Title-New Help-expected_field0]`
- U129-WB-02: `Unit/bo_test_c2/test_U129_CfPFlow_update_field_config.py::test_cfp_flow_update_field_config_branches[initial_fields2-Created Label-Created Help-expected_field2]`
- U129-WB-03: `Unit/bo_test_c2/test_U129_CfPFlow_update_field_config.py::test_cfp_flow_update_field_config_branches[initial_fields1-None-None-expected_field1]`
- U129-WB-04: `Unit/bo_test_c2/test_U129_CfPFlow_update_field_config.py::test_cfp_flow_update_field_config_branches[initial_fields3-None-None-expected_field3]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
