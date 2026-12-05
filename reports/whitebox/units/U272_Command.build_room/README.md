# U272 · `Command.build_room`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 4/4 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/management/commands/create_test_event.py`](../../../../src/pretalx/common/management/commands/create_test_event.py) dòng 134–144 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 1 |
| File test | [`test_common_cmd_create_test_event_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_cmd_create_test_event_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
134      def build_room(self):
135          name = " ".join(
136              [
137                  clr
138                  for clr in re.split(r"([A-Z][a-z]*\d*)", self.fake.color_name())
139                  if clr
140              ]
141          )
142          return Room.objects.create(
143              event=self.event, name=f"{name} Room", position=self.fake.random_digit()
144          )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L135–142: name = #quot; #quot;.join( … return Room.objects.create("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `for clr in re.split(r"([A-Z][a-z]*\d*)", self.fake.color_name())` (L138) | vòng lặp for | lặp: U272-WB-01 | thoát: U272-WB-01 |
| 2 | `clr` (L139) | lọc comprehension | Đúng: U272-WB-01 | Sai: U272-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U272-WB-01 | Kịch bản dựng trong test: splits camel case color and creates room | assert room.name == "Dark Blue2 Room"; assert room.position == 4; assert room.event is cmd.event; … (+1 assert) | for clr in re.split(r"([A-Z][a-z]*\d*)", self.fak… = lặp; for clr in re.split(r"([A-Z][a-z]*\d*)", self.fak… = thoát; clr = Sai; clr = Đúng | Pass |

Test tương ứng (pytest node id):

- U272-WB-01: `Unit/whitebox/test_common_cmd_create_test_event_units.py::test_build_room_splits_camel_case_color_and_creates_room`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
