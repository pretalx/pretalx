# U062 · `FormLoggingMixin.form_valid`

**Đã phủ đủ C2: 14/14 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/views/generic.py`](../../../../src/pretalx/common/views/generic.py) dòng 134–168 |
| Độ phức tạp Radon (CC) | 13 |
| CFG | N = 17 nút, E = 23 cạnh |
| V(G) = số quyết định + 1 | 7 + 1 = 8 (= E − N + 2 = 23 − 17 + 2) |
| Nhánh C2 | 14/14 |
| Số test case | 5 |
| File test | [`test_U062_FormLoggingMixin_form_valid.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U062_FormLoggingMixin_form_valid.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
134      def form_valid(self, form, skip_logging=False):
135          _has_super = hasattr(super(), "form_valid")
136  
137          if skip_logging:
138              if _has_super:
139                  return super().form_valid(form)
140              return self._save_form(form)
141  
142          old_data = None
143          if (
144              self.object
145              and hasattr(self.object, "get_instance_data")
146              and not self.object._state.adding
147          ):
148              old_object = self.object.__class__.objects.get(pk=self.object.pk)
149              old_data = old_object.get_instance_data()
150  
151          result = super().form_valid(form) if _has_super else self._save_form(form)
152  
153          action = getattr(self, "action", getattr(self, "permission_action", None))
154          if message := self.messages.get(action):
155              messages.success(self.request, message)
156  
157          if form.has_changed() and hasattr(self.object, "log_action"):
158              new_data = None
159              if hasattr(self.object, "get_instance_data"):
160                  new_data = self.object.get_instance_data()
161  
162              log_kwargs = self.get_log_kwargs()
163              if old_data is not None and new_data is not None:
164                  log_kwargs["old_data"] = old_data
165                  log_kwargs["new_data"] = new_data
166  
167              self.object.log_action(self.get_log_action(), **log_kwargs)
168          return result
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L135–137: if skip_logging"}
  B2{"L138: if _has_super"}
  B3["L139: return super().form_valid(form)"]
  B4["L140: return self._save_form(form)"]
  B5{"L142–143: if self.object and hasattr(self.object, 'get_instance_data'…"}
  B6["L148–149: old_object = self.object.__cl… … old_data = old_object.get_ins…"]
  B7{"L151–154: if (message := self.messages.get(action))"}
  B8["L155: messages.success(self.request, message)"]
  B9{"L157: if form.has_changed() and hasattr(self.object, 'log_action')"}
  B10{"L158–159: if hasattr(self.object, 'get_instance_data')"}
  B11["L160: new_data = self.object.get_instance_data()"]
  B12{"L162–163: if old_data is not None and new_data is not None"}
  B13["L164–165: log_kwargs[#quot;old_data#quo… … log_kwargs[#quot;new_data#quo…"]
  B14["L167: self.object.log_action(self.get_log_action(), **log_kwargs)"]
  B15["L168: return result"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B5
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> EXIT
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B7
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B9
  B9 -- Đúng --> B10
  B9 -- Sai --> B15
  B10 -- Đúng --> B11
  B10 -- Sai --> B12
  B11 --> B12
  B12 -- Đúng --> B13
  B12 -- Sai --> B14
  B13 --> B14
  B14 --> B15
  B15 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L137→L138 (Đúng) | U062-WB-03, U062-WB-05 |
| 2 | L137→L142 (Sai) | U062-WB-04, U062-WB-02, U062-WB-01 |
| 3 | L138→L139 (Đúng) | U062-WB-03 |
| 4 | L138→L140 (Sai) | U062-WB-05 |
| 5 | L143→L148 (Đúng) | U062-WB-01 |
| 6 | L143→L151 (Sai) | U062-WB-04, U062-WB-02 |
| 7 | L154→L155 (Đúng) | U062-WB-02, U062-WB-01 |
| 8 | L154→L157 (Sai) | U062-WB-04 |
| 9 | L157→L158 (Đúng) | U062-WB-02, U062-WB-01 |
| 10 | L157→L168 (Sai) | U062-WB-04 |
| 11 | L159→L160 (Đúng) | U062-WB-01 |
| 12 | L159→L162 (Sai) | U062-WB-02 |
| 13 | L163→L164 (Đúng) | U062-WB-01 |
| 14 | L163→L167 (Sai) | U062-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U062-WB-01 | Kịch bản dựng trong test: form logging mixin form valid logs old and new data with super | assert result == "super-saved"; assert len(success_calls) == 1; assert success_calls[0][0] is view.request; … (+1 assert) | L137→L142 (Sai); L143→L148 (Đúng); L154→L155 (Đúng); L157→L158 (Đúng); L159→L160 (Đúng); L163→L164 (Đúng) | Pass |
| U062-WB-02 | Kịch bản dựng trong test: form logging mixin form valid logs without instance data | assert result == "ok"; assert obj.logged == [(".create", {"person": "carol", "orga": True})] | L137→L142 (Sai); L143→L151 (Sai); L154→L155 (Đúng); L157→L158 (Đúng); L159→L162 (Sai); L163→L167 (Sai) | Pass |
| U062-WB-03 | Kịch bản dựng trong test: form logging mixin form valid skip logging with super | assert view.form_valid(form, skip_logging=True) == "super-result" | L137→L138 (Đúng); L138→L139 (Đúng) | Pass |
| U062-WB-04 | Kịch bản dựng trong test: form logging mixin form valid without super without message and no log | assert response.status_code == 302; assert response["Location"] == "/next/"; assert success_calls == [] | L137→L142 (Sai); L143→L151 (Sai); L154→L157 (Sai); L157→L168 (Sai) | Pass |
| U062-WB-05 | Kịch bản dựng trong test: form logging mixin form valid skip logging without super | assert response.status_code == 302; assert response["Location"] == "/done/"; assert view.object is instance; … (+1 assert) | L137→L138 (Đúng); L138→L140 (Sai) | Pass |

Test tương ứng (pytest node id):

- U062-WB-01: `Unit/bo_test_c2/test_U062_FormLoggingMixin_form_valid.py::test_form_logging_mixin_form_valid_logs_old_and_new_data_with_super`
- U062-WB-02: `Unit/bo_test_c2/test_U062_FormLoggingMixin_form_valid.py::test_form_logging_mixin_form_valid_logs_without_instance_data`
- U062-WB-03: `Unit/bo_test_c2/test_U062_FormLoggingMixin_form_valid.py::test_form_logging_mixin_form_valid_skip_logging_with_super`
- U062-WB-04: `Unit/bo_test_c2/test_U062_FormLoggingMixin_form_valid.py::test_form_logging_mixin_form_valid_without_super_without_message_and_no_log`
- U062-WB-05: `Unit/bo_test_c2/test_U062_FormLoggingMixin_form_valid.py::test_form_logging_mixin_form_valid_skip_logging_without_super`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
