# U112 · `AnswerSerializer.validate`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/api/serializers/question.py`](../../../../src/pretalx/api/serializers/question.py) dòng 274–297 |
| Độ phức tạp Radon (CC) | 9 |
| CFG | N = 9 nút, E = 11 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 11 − 9 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 3 |
| File test | [`test_U112_AnswerSerializer_validate.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U112_AnswerSerializer_validate.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
274      def validate(self, data):
275          data = super().validate(data)
276          question = self.get_with_fallback(data, "question")
277          if "options" in data and question.variant == QuestionVariant.MULTIPLE:
278              try:
279                  validate_option_count(
280                      data["options"], question.min_options, question.max_options
281                  )
282              except DjangoValidationError as exc:
283                  raise exceptions.ValidationError({"options": exc.messages}) from exc
284          if data.get("answer_file") and question.variant == QuestionVariant.FILE:
285              extensions = [
286                  ext
287                  for exts in resolve_file_types(question.allowed_file_types).values()
288                  for ext in exts
289              ]
290              if Path(data["answer_file"].name).suffix.lower() not in extensions:
291                  raise exceptions.ValidationError(
292                      {
293                          "answer_file": "This file type is not allowed for this "
294                          f"question, it has to be one of: {', '.join(extensions)}"
295                      }
296                  )
297          return data
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L275–277: if 'options' in data and question.variant == QuestionVarian…"}
  B2["L278–279: try: … validate_option_count("]
  B3["L282–283: except DjangoValidationError … … raise exceptions.ValidationEr…"]
  B4{"L284: if data.get('answer_file') and question.variant == Question…"}
  B5{"L285–290: if Path(data['answer_file'].name).suffix.lower() not in ext…"}
  B6["L291: raise exceptions.ValidationError("]
  B7["L297: return data"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B4
  B2 --> B4
  B3 --> EXIT
  B4 -- Đúng --> B5
  B4 -- Sai --> B7
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> EXIT
  B7 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L277→L278 (Đúng) | U112-WB-02 |
| 2 | L277→L284 (Sai) | U112-WB-03, U112-WB-01 |
| 3 | L284→L285 (Đúng) | U112-WB-03, U112-WB-01 |
| 4 | L284→L297 (Sai) | U112-WB-02 |
| 5 | L290→L291 (Đúng) | U112-WB-03 |
| 6 | L290→L297 (Sai) | U112-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U112-WB-01 | Kịch bản dựng trong test: answer serializer validate file allowed extension | assert result == data | L277→L284 (Sai); L284→L285 (Đúng); L290→L297 (Sai) | Pass |
| U112-WB-02 | Kịch bản dựng trong test: answer serializer validate multiple valid options | assert result == data; assert calls == [(["opt1"], 1, 2)] | L277→L278 (Đúng); L284→L297 (Sai) | Pass |
| U112-WB-03 | Kịch bản dựng trong test: answer serializer validate file disallowed extension raises | assert "answer_file" in exc_info.value.detail; ném exceptions.ValidationError | L277→L284 (Sai); L284→L285 (Đúng); L290→L291 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U112-WB-01: `Unit/bo_test_c2/test_U112_AnswerSerializer_validate.py::test_answer_serializer_validate_file_allowed_extension`
- U112-WB-02: `Unit/bo_test_c2/test_U112_AnswerSerializer_validate.py::test_answer_serializer_validate_multiple_valid_options`
- U112-WB-03: `Unit/bo_test_c2/test_U112_AnswerSerializer_validate.py::test_answer_serializer_validate_file_disallowed_extension_raises`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
