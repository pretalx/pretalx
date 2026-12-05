# U326 · `_save_image_as_webp`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/image.py`](../../../../src/pretalx/common/image.py) dòng 76–103 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U326_save_image_as_webp.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U326_save_image_as_webp.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 76  def _save_image_as_webp(img, field, filename, *, source):
 77      """Save a PIL image as WebP to a model field safely."""
 78      buffer = BytesIO()
 79      img.save(
 80          buffer,
 81          format="WEBP",
 82          quality=95,  # Not too much compression in case images are used in print
 83          method=6,  # Max effort / smallest image, as we run async
 84          lossless=False,
 85      )
 86      source_name = source.name
 87      field.save(filename, ContentFile(buffer.getvalue()), save=False)
 88      instance = field.instance
 89      # If a new file was uploaded while we processed the old one, we do not
 90      # want to everride it.
 91      with transaction.atomic():
 92          current_name = (
 93              type(instance)
 94              ._base_manager.select_for_update()
 95              .filter(pk=instance.pk)
 96              .values_list(source.field.name, flat=True)
 97              .first()
 98          )
 99          if current_name == source_name:
100              instance.save(update_fields=[field.field.name])
101              return True
102      field.storage.delete(field.name)
103      return False
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L78–99: if current_name == source_name"}
  B2["L100–101: instance.save(update_fields=[… … return True"]
  B3["L102–103: field.storage.delete(field.na… … return False"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L99→L100 (Đúng) | U326-WB-02 |
| 2 | L99→L102 (Sai) | U326-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U326-WB-01 | current_name='newer.png' | expected_saved=False; expected_deleted=True ¦ assert result is expected_saved; assert saved_files == [("avatar.webp", False)]; assert instance.saved_fields == ["avatar"]; … (+3 assert) | L99→L102 (Sai) | Pass |
| U326-WB-02 | current_name='orig.png' | expected_saved=True; expected_deleted=False ¦ assert result is expected_saved; assert saved_files == [("avatar.webp", False)]; assert instance.saved_fields == ["avatar"]; … (+3 assert) | L99→L100 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U326-WB-01: `Unit/bo_test_c2/test_U326_save_image_as_webp.py::test_save_image_as_webp_commits_or_discards[newer.png-False-True]`
- U326-WB-02: `Unit/bo_test_c2/test_U326_save_image_as_webp.py::test_save_image_as_webp_commits_or_discards[orig.png-True-False]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
