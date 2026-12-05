# U222 · `validate_resource_link_xor_file`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/validators/resource.py`](../../../../src/pretalx/submission/validators/resource.py) dòng 8–14 |
| Độ phức tạp Radon (CC) | 5 |
| CFG | N = 6 nút, E = 7 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 7 − 6 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 3 |
| File test | [`test_U222_validate_resource_link_xor_file.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U222_validate_resource_link_xor_file.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 8  def validate_resource_link_xor_file(*, link, resource):
 9      if link and resource:
10          raise ValidationError(
11              _("Please either provide a link or upload a file, you cannot do both!")
12          )
13      if not link and not resource:
14          raise ValidationError(_("Please provide a link or upload a file!"))
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L9: if link and resource"}
  B2["L10: raise ValidationError("]
  B3{"L13: if not link and (not resource)"}
  B4["L14: raise ValidationError(_(#quot;Please provide a link or upload a …"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> EXIT
  B4 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L9→L10 (Đúng) | U222-WB-02 |
| 2 | L9→L13 (Sai) | U222-WB-01, U222-WB-03 |
| 3 | L13→L14 (Đúng) | U222-WB-01 |
| 4 | L13→thoát hàm (Sai) | U222-WB-03 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U222-WB-01 | link=''; resource=None | expected_fragment='provide a link or upload a file' ¦ assert expected_fragment in str(exc_info.value); ném ValidationError | L9→L13 (Sai); L13→L14 (Đúng) | Pass |
| U222-WB-02 | link='https://example.com/slides.pdf'; resource='slides.pdf' | expected_fragment='cannot do both' ¦ assert expected_fragment in str(exc_info.value); ném ValidationError | L9→L10 (Đúng) | Pass |
| U222-WB-03 | link=None; resource='slides.pdf' | Không ném ngoại lệ (test không có assert: chạy hết là đạt) | L9→L13 (Sai); L13→thoát hàm (Sai) | Pass |

Test tương ứng (pytest node id):

- U222-WB-01: `Unit/bo_test_c2/test_U222_validate_resource_link_xor_file.py::test_validate_resource_link_xor_file_invalid[-None-provide a link or upload a file]`
- U222-WB-02: `Unit/bo_test_c2/test_U222_validate_resource_link_xor_file.py::test_validate_resource_link_xor_file_invalid[https://example.com/slides.pdf-slides.pdf-cannot do both]`
- U222-WB-03: `Unit/bo_test_c2/test_U222_validate_resource_link_xor_file.py::test_validate_resource_link_xor_file_valid[None-slides.pdf]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
