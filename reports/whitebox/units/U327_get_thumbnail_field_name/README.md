# U327 · `get_thumbnail_field_name`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/image.py`](../../../../src/pretalx/common/image.py) dòng 187–191 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_U052_process_image.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U052_process_image.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
187  def get_thumbnail_field_name(image, size):
188      thumbnail_field_name = f"{image.field.name}_thumbnail"
189      if size != "default":
190          thumbnail_field_name += f"_{size}"
191      return thumbnail_field_name
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L188–189: if size != 'default'"}
  B2["L190: thumbnail_field_name += f#quot;_{size}#quot;"]
  B3["L191: return thumbnail_field_name"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L189→L190 (Đúng) | U327-WB-01 |
| 2 | L189→L191 (Sai) | U327-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U327-WB-01 | Kịch bản dựng trong test: process image deletes unidentified image and thumbnails | assert deleted == ["avatar", "default"]; assert saved == [["avatar", "avatar_thumbnail"]] | L189→L190 (Đúng); L189→L191 (Sai) | Pass |

Test tương ứng (pytest node id):

- U327-WB-01: `Unit/bo_test_c2/test_U052_process_image.py::test_process_image_deletes_unidentified_image_and_thumbnails`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
