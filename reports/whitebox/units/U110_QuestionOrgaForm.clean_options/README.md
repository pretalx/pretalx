# U110 · `QuestionOrgaForm.clean_options`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/interfaces/forms/question.py`](../../../../src/pretalx/submission/interfaces/forms/question.py) dòng 463–482 |
| Độ phức tạp Radon (CC) | 10 |
| CFG | N = 7 nút, E = 7 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 7 − 7 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U110_QuestionOrgaForm_clean_options.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U110_QuestionOrgaForm_clean_options.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
463      def clean_options(self):
464          # read uploaded file, return list of strings or list of i18n strings
465          options = self.cleaned_data.get("options")
466          if not options:
467              return
468          try:
469              content = options.read().decode("utf-8")
470          except (OSError, UnicodeDecodeError):
471              raise forms.ValidationError(_("Could not read file.")) from None
472  
473          try:
474              options = json.loads(content)
475              if not isinstance(options, list):
476                  raise TypeError(_("JSON file does not contain a list."))  # noqa: TRY301  -- caught as fallback to line-split
477              if not all(isinstance(opt, dict) for opt in options):
478                  raise TypeError(_("JSON file does not contain a list of objects."))  # noqa: TRY301  -- caught as fallback to line-split
479              return [LazyI18nString(data=opt) for opt in options]
480          except (ValueError, TypeError):
481              options = content.split("\n")
482              return [opt.strip() for opt in options if opt.strip()]
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L465–466: if not options"}
  B2["L467: return"]
  B3["L468–479: try: … return [LazyI18nString(data=o…"]
  B4["L470–471: except (OSError, UnicodeDecod… … raise forms.ValidationError(_…"]
  B5["L480–482: except (ValueError, TypeError… … return [opt.strip() for opt i…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> EXIT
  B4 --> EXIT
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L466→L467 (Đúng) | U110-WB-02 |
| 2 | L466→L468 (Sai) | U110-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U110-WB-01 | payload=b'First\n\n  Second  \n' | expected=['First', 'Second'] ¦ assert form.clean_options() == expected | L466→L468 (Sai) | Pass |
| U110-WB-02 | Kịch bản dựng trong test: question orga form clean options none | assert form.clean_options() is None | L466→L467 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U110-WB-01: `Unit/bo_test_c2/test_U110_QuestionOrgaForm_clean_options.py::test_question_orga_form_clean_options_falls_back_to_lines[First\n\n  Second  \n-expected2]`
- U110-WB-02: `Unit/bo_test_c2/test_U110_QuestionOrgaForm_clean_options.py::test_question_orga_form_clean_options_none`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
