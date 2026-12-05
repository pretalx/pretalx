# U262 · `TemplateFlowStep.get_context_data`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 4/4 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/cfp/flow/base.py`](../../../../src/pretalx/cfp/flow/base.py) dòng 113–126 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 1 |
| File test | [`test_U262_TemplateFlowStep_get_context_data.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U262_TemplateFlowStep_get_context_data.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
113      def get_context_data(self, **kwargs):
114          kwargs.setdefault("step", self)
115          kwargs.setdefault("event", self.event)
116          kwargs.setdefault("prev_url", self.get_prev_url(self.request))
117          kwargs.setdefault("next_url", self.get_next_url(self.request))
118          kwargs.setdefault(
119              "cfp_flow",
120              [
121                  step
122                  for step in self.event.cfp_flow.steps
123                  if step.is_applicable(self.request)
124              ],
125          )
126          return kwargs
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L114–126: kwargs.setdefault(#quot;step#… … return kwargs"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `for step in self.event.cfp_flow.steps` (L122) | vòng lặp for | lặp: U262-WB-01 | thoát: U262-WB-01 |
| 2 | `step.is_applicable(self.request)` (L123) | lọc comprehension | Đúng: U262-WB-01 | Sai: U262-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U262-WB-01 | Kịch bản dựng trong test: template flow step get context data populates defaults | assert context["step"] is step; assert context["event"] is event; assert context["prev_url"] is None; … (+3 assert) | for step in self.event.cfp_flow.steps = lặp; for step in self.event.cfp_flow.steps = thoát; step.is_applicable(self.request) = Sai; step.is_applicable(self.request) = Đúng | Pass |

Test tương ứng (pytest node id):

- U262-WB-01: `Unit/bo_test_c2/test_U262_TemplateFlowStep_get_context_data.py::test_template_flow_step_get_context_data_populates_defaults`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
