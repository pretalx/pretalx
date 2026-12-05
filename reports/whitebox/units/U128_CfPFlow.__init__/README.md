# U128 · `CfPFlow.__init__`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/cfp/flow/flow.py`](../../../../src/pretalx/cfp/flow/flow.py) dòng 45–65 |
| Độ phức tạp Radon (CC) | 8 |
| CFG | N = 13 nút, E = 15 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 15 − 13 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 1 |
| File test | [`test_U128_CfPFlow___init.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U128_CfPFlow___init.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
45      def __init__(self, event):
46          self.event = event
47          data = event.cfp.settings["flow"]
48          self.config = self.get_config(data)
49  
50          steps = [step(event=event) for step in DEFAULT_STEPS]
51          for __, response in cfp_steps.send_robust(self.event):
52              if isinstance(response, Exception):
53                  LOGGER.warning(str(response))
54                  continue
55              steps.extend(step_class(event=event) for step_class in response)
56          steps = sorted(steps, key=lambda step: step.priority)
57          self.steps_dict = OrderedDict()
58          for step in steps:
59              self.steps_dict[step.identifier] = step
60          previous_step = None
61          for step in steps:
62              step._previous = previous_step  # noqa: SLF001  -- building linked list within same module
63              if previous_step:
64                  previous_step._next = step  # noqa: SLF001  -- building linked list within same module
65              previous_step = step
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L46–50: self.event = event … steps = [step(event=event) fo…"]
  B2{"L51: for (__, response) in cfp_steps.send_robust(self.event)"}
  B3{"L52: if isinstance(response, Exception)"}
  B4["L53–54: LOGGER.warning(str(response)) … continue"]
  B5["L55: steps.extend(step_class(event=event) for step_class in resp…"]
  B6["L56–57: steps = sorted(steps, key=lam… … self.steps_dict = OrderedDict…"]
  B7{"L58: for step in steps"}
  B8["L59: self.steps_dict[step.identifier] = step"]
  B9["L60: previous_step = None"]
  B10["L61: for step in steps:"]
  B11["L63–65: if previous_step: … previous_step = step"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B6
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B2
  B5 --> B2
  B6 --> B7
  B7 -- lặp --> B8
  B7 -- thoát vòng lặp --> B9
  B8 --> B7
  B9 --> B10
  B10 --> EXIT
  B11 --> B10
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L51→L52 (lặp) | U128-WB-01 |
| 2 | L51→L56 (thoát vòng lặp) | U128-WB-01 |
| 3 | L52→L53 (Đúng) | U128-WB-01 |
| 4 | L52→L55 (Sai) | U128-WB-01 |
| 5 | L58→L59 (lặp) | U128-WB-01 |
| 6 | L58→L60 (thoát vòng lặp) | U128-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U128-WB-01 | Kịch bản dựng trong test: cfp flow init links default and signal steps and logs errors | assert warnings == ["plugin failure"]; assert list(cfp_flow.steps_dict.keys()) == [ "default_low", "plugin_mid", "default_high", ]; assert low._previous is None; … (+5 assert) | L51→L52 (lặp); L51→L56 (thoát vòng lặp); L52→L53 (Đúng); L52→L55 (Sai); L58→L59 (lặp); L58→L60 (thoát vòng lặp) | Pass |

Test tương ứng (pytest node id):

- U128-WB-01: `Unit/bo_test_c2/test_U128_CfPFlow___init.py::test_cfp_flow_init_links_default_and_signal_steps_and_logs_errors`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
