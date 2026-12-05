# U160 · `Button.__init__`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 12/12 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/ui.py`](../../../../src/pretalx/common/ui.py) dòng 23–55 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_U160_Button___init.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U160_Button___init.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
23      def __init__(
24          self,
25          *,
26          label="",
27          color="",
28          size="",
29          icon="",
30          extra_classes="",
31          name="",
32          value="",
33          _type="",
34          _id=None,
35      ):
36          self.label = label or self.label
37          self.name = name
38          self.value = value
39          self.color = color or self.color
40          self.size = size or self.size
41          self.icon = icon or (self.icon if icon is not None else None)
42          self.extra_classes = extra_classes
43          self.type = _type or self._type
44          self.id = _id
45          self.template_context = (
46              "label",
47              "color",
48              "size",
49              "icon",
50              "extra_classes",
51              "name",
52              "value",
53              "type",
54              "id",
55          )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L36–45: self.label = label or self.la… … self.template_context = ("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `label` (L36) | toán hạng or | Đúng: U160-WB-01 | Sai: U160-WB-02, U160-WB-01 |
| 2 | `color` (L39) | toán hạng or | Đúng: U160-WB-01 | Sai: U160-WB-02, U160-WB-01 |
| 3 | `size` (L40) | toán hạng or | Đúng: U160-WB-01 | Sai: U160-WB-02, U160-WB-01 |
| 4 | `icon` (L41) | toán hạng or | Đúng: U160-WB-01 | Sai: U160-WB-02, U160-WB-01 |
| 5 | `icon is not None` (L41) | biểu thức ba ngôi | Đúng: U160-WB-02 | Sai: U160-WB-01 |
| 6 | `_type` (L43) | toán hạng or | Đúng: U160-WB-01 | Sai: U160-WB-02, U160-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U160-WB-01 | Kịch bản dựng trong test: with custom arguments and none icon | assert custom.label == "Publish"; assert custom.color == "primary"; assert custom.size == "lg"; … (+7 assert) | label = Sai; label = Đúng; color = Sai; color = Đúng; size = Sai; size = Đúng; icon = Sai; icon = Đúng; icon is not None = Sai; _type = Sai; _type = Đúng | Pass |
| U160-WB-02 | Kịch bản dựng trong test: uses defaults | assert button.label == Button.label; assert button.color == "success"; assert button.size == ""; … (+7 assert) | label = Sai; color = Sai; size = Sai; icon = Sai; icon is not None = Đúng; _type = Sai | Pass |

Test tương ứng (pytest node id):

- U160-WB-01: `Unit/bo_test_c2/test_U160_Button___init.py::test_button_init_with_custom_arguments_and_none_icon`
- U160-WB-02: `Unit/bo_test_c2/test_U160_Button___init.py::test_button_init_uses_defaults`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
