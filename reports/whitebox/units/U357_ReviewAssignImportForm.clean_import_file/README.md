# U357 · `ReviewAssignImportForm.clean_import_file`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 1/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/forms/review.py`](../../../../src/pretalx/orga/forms/review.py) dòng 243–249 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 4 nút, E = 3 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 3 − 4 + 2) |
| Nhánh C2 | N/A |
| Số test case | 1 |
| File test | [`test_U357_ReviewAssignImportForm_clean_import_file.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U357_ReviewAssignImportForm_clean_import_file.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
243      def clean_import_file(self):
244          uploaded_file = self.cleaned_data["import_file"]
245          try:
246              data = json.load(uploaded_file)
247          except (ValueError, UnicodeDecodeError):
248              raise forms.ValidationError(self.JSON_ERROR_MESSAGE) from None
249          return data
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L244–249: uploaded_file = self.cleaned_… … return data"]
  B2["L247–248: except (ValueError, UnicodeDe… … raise forms.ValidationError(s…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
  B2 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định duy nhất là khớp `except`; coverage.py không coi `try/except` là nhánh.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `except (ValueError, UnicodeDecodeError)` (L247) | except | khớp: U357-WB-01 | không khớp: **chưa phủ** |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U357-WB-01 | bad_file=<_io.StringIO object at 0x0000025930E64640> | ném forms.ValidationError | except (ValueError, UnicodeDecodeError) = khớp | Pass |

Test tương ứng (pytest node id):

- U357-WB-01: `Unit/bo_test_c2/test_U357_ReviewAssignImportForm_clean_import_file.py::test_review_assign_import_form_clean_import_file_rejects_invalid_json[bad_file0]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
