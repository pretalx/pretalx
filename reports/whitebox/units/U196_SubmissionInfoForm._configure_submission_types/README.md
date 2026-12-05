# U196 · `SubmissionInfoForm._configure_submission_types`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/interfaces/forms/submission.py`](../../../../src/pretalx/submission/interfaces/forms/submission.py) dòng 139–156 |
| Độ phức tạp Radon (CC) | 6 |
| CFG | N = 8 nút, E = 10 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 10 − 8 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 1 |
| File test | [`test_U196_SubmissionInfoForm__configure_submission_types.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U196_SubmissionInfoForm__configure_submission_types.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
139      def _configure_submission_types(self):
140          if self.event.cfp.require_duration:
141              # Hide default duration, it's never used as the duration field is required
142              self.fields["submission_type"].widget.description_field = None
143          types, restricted_by_access_code = available_submission_types_for_submitter(
144              self.event, access_code=self._resolved_access_code, instance=self.instance
145          )
146          if self._submission_type_locked():
147              self.fields["submission_type"].queryset = types
148              self.fields["submission_type"].disabled = True
149              return
150          self._bind_choice_field("submission_type", types, restricted_by_access_code)
151          if (
152              "submission_type" in self.fields
153              and "duration" in self.fields
154              and not self.fields["duration"].required
155          ):
156              self.fields["duration"].help_text += " " + str(phrases.base.duration_help)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L140: if self.event.cfp.require_duration"}
  B2["L142: self.fields[#quot;submission_type#quot;].widget.description_field = N…"]
  B3{"L143–146: if self._submission_type_locked()"}
  B4["L147–149: self.fields[#quot;submission_… … return"]
  B5{"L150–151: if 'submission_type' in self.fields and 'duration' in self.…"}
  B6["L156: self.fields[#quot;duration#quot;].help_text += #quot; #quot; + str(phrases.base…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> EXIT
  B6 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L140→L142 (Đúng) | U196-WB-01 |
| 2 | L140→L143 (Sai) | U196-WB-01 |
| 3 | L146→L147 (Đúng) | U196-WB-01 |
| 4 | L146→L150 (Sai) | U196-WB-01 |
| 5 | L151→L156 (Đúng) | U196-WB-01 |
| 6 | L151→thoát hàm (Sai) | U196-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U196-WB-01 | Kịch bản dựng trong test: submission info form configure submission types branches | assert form.fields["submission_type"].widget.description_field is None; assert form.fields["submission_type"].disabled is True; assert bound_calls == [("submission_type", False)]; … (+2 assert) | L140→L142 (Đúng); L140→L143 (Sai); L146→L147 (Đúng); L146→L150 (Sai); L151→L156 (Đúng); L151→thoát hàm (Sai) | Pass |

Test tương ứng (pytest node id):

- U196-WB-01: `Unit/bo_test_c2/test_U196_SubmissionInfoForm__configure_submission_types.py::test_submission_info_form_configure_submission_types_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
