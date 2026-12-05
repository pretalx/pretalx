# U369 · `CfPTextDetail.form_valid`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/cfp.py`](../../../../src/pretalx/orga/views/cfp.py) dòng 158–179 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 4 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (đồ thị có P = 2 thành phần rời: E − N + 2P = 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_U369_CfPTextDetail_form_valid.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U369_CfPTextDetail_form_valid.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
157      @transaction.atomic
158      def form_valid(self, form):
159          if not self.sform.is_valid():  # pragma: no cover -- sform has only optional boolean fields, cannot be made invalid through POST
160              messages.error(self.request, phrases.base.error_saving_changes)
161              return self.form_invalid(form)
162          messages.success(self.request, phrases.base.saved)
163          with (
164              log_settings_changes(
165                  self.object,
166                  "pretalx.cfp.update",
167                  person=self.request.user,
168                  forms=(form,),
169              ),
170              log_settings_changes(
171                  self.request.event,
172                  "pretalx.event.update",
173                  person=self.request.user,
174                  forms=(self.sform,),
175              ),
176          ):
177              result = super().form_valid(form)
178              self.sform.save()
179          return result
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L159: if not self.sform.is_valid(): # pragma: no cover -- sform h…"]
  B2["L162–179: messages.success(self.request… … return result"]
  EXIT(["Kết thúc"])
  START --> B1
  B2 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: cấu hình coverage của dự án loại trừ các dòng quyết định (`# noqa`, `# pragma: no cover` trong `pyproject.toml`), nên coverage.py không đo.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `self.sform.is_valid()` (L159) | if | Đúng: U369-WB-01 | Sai: U369-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U369-WB-01 | Kịch bản dựng trong test: cfp text detail form valid | assert result == "super-result"; assert recorded["sform_save"] == [True]; assert recorded["super"] == ["main-form"]; … (+2 assert) | self.sform.is_valid() = Đúng | Pass |
| U369-WB-02 | Kịch bản dựng trong test: cfp text detail form valid invalid sform | assert result == "invalid-response"; assert recorded["invalid"] == ["main-form"]; assert len(recorded["error"]) == 1 | self.sform.is_valid() = Sai | Pass |

Test tương ứng (pytest node id):

- U369-WB-01: `Unit/bo_test_c2/test_U369_CfPTextDetail_form_valid.py::test_cfp_text_detail_form_valid`
- U369-WB-02: `Unit/bo_test_c2/test_U369_CfPTextDetail_form_valid.py::test_cfp_text_detail_form_valid_invalid_sform`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
