# U041 · `ProfilePictureField.clean`

**Đã phủ đủ C2: 22/22 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/forms/fields.py`](../../../../src/pretalx/common/forms/fields.py) dòng 291–350 |
| Độ phức tạp Radon (CC) | 16 |
| CFG | N = 26 nút, E = 36 cạnh |
| V(G) = số quyết định + 1 | 11 + 1 = 12 (= E − N + 2 = 36 − 26 + 2) |
| Nhánh C2 | 22/22 |
| Số test case | 4 |
| File test | [`test_U041_ProfilePictureField_clean.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U041_ProfilePictureField_clean.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
291      def clean(self, value, initial=None):
292          if not isinstance(value, dict):
293              return None
294  
295          action = value.get("action", "keep")
296          file = value.get("file")
297  
298          if action == "keep":
299              if self.required and not self.current_picture:
300                  raise ValidationError(
301                      _("Please provide a profile picture!"), code="required"
302                  )
303              return None
304  
305          if action == "remove":
306              if self.required:
307                  raise ValidationError(
308                      _("Please provide a profile picture!"), code="required"
309                  )
310              return False
311  
312          if action.startswith("select_"):
313              if self.upload_only:
314                  raise ValidationError(_("Invalid picture selection."), code="invalid")
315              pk_str = action[len("select_") :]
316              try:
317                  pk = int(pk_str)
318              except (ValueError, TypeError):
319                  raise ValidationError(
320                      _("Invalid picture selection."), code="invalid"
321                  ) from None
322              try:
323                  return ProfilePicture.objects.get(pk=pk, user=self.user)
324              except ProfilePicture.DoesNotExist:
325                  raise ValidationError(
326                      _("Invalid picture selection."), code="invalid"
327                  ) from None
328  
329          if action == "upload":
330              if not file:
331                  raise ValidationError(_("No file was uploaded."), code="required")
332              extension = Path(file.name).suffix.lower()
333              valid_type = (
334                  extension in IMAGE_EXTENSIONS
335                  and file.content_type in self.ALLOWED_TYPES
336              )
337              if not valid_type:
338                  raise ValidationError(
339                      _("Please upload an image file (JPG, PNG, GIF, or WebP)."),
340                      code="invalid",
341                  )
342              if file.size > self.MAX_SIZE:
343                  raise ValidationError(
344                      _("Please do not upload files larger than {size}!").format(
345                          size="10 MB"
346                      ),
347                      code="invalid",
348                  )
349              validate_image(file)
350              return file
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L292: if not isinstance(value, dict)"}
  B2["L293: return None"]
  B3{"L295–298: if action == 'keep'"}
  B4{"L299: if self.required and (not self.current_picture)"}
  B5["L300: raise ValidationError("]
  B6["L303: return None"]
  B7{"L305: if action == 'remove'"}
  B8{"L306: if self.required"}
  B9["L307: raise ValidationError("]
  B10["L310: return False"]
  B11{"L312: if action.startswith('select_')"}
  B12{"L313: if self.upload_only"}
  B13["L314: raise ValidationError(_(#quot;Invalid picture selection.#quot;), code…"]
  B14["L315–323: pk_str = action[len(#quot;sel… … return ProfilePicture.objects…"]
  B15["L318–319: except (ValueError, TypeError… … raise ValidationError("]
  B16["L324–325: except ProfilePicture.DoesNot… … raise ValidationError("]
  B17{"L329: if action == 'upload'"}
  B18{"L330: if not file"}
  B19["L331: raise ValidationError(_(#quot;No file was uploaded.#quot;), code=#quot;req…"]
  B20{"L332–337: if not valid_type"}
  B21["L338: raise ValidationError("]
  B22{"L342: if file.size #gt; self.MAX_SIZE"}
  B23["L343: raise ValidationError("]
  B24["L349–350: validate_image(file) … return file"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B7
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> EXIT
  B6 --> EXIT
  B7 -- Đúng --> B8
  B7 -- Sai --> B11
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> EXIT
  B10 --> EXIT
  B11 -- Đúng --> B12
  B11 -- Sai --> B17
  B12 -- Đúng --> B13
  B12 -- Sai --> B14
  B13 --> EXIT
  B14 --> EXIT
  B15 --> EXIT
  B16 --> EXIT
  B17 -- Đúng --> B18
  B17 -- Sai --> EXIT
  B18 -- Đúng --> B19
  B18 -- Sai --> B20
  B19 --> EXIT
  B20 -- Đúng --> B21
  B20 -- Sai --> B22
  B21 --> EXIT
  B22 -- Đúng --> B23
  B22 -- Sai --> B24
  B23 --> EXIT
  B24 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L292→L293 (Đúng) | U041-WB-04 |
| 2 | L292→L295 (Sai) | U041-WB-02, U041-WB-01, U041-WB-04, U041-WB-03 |
| 3 | L298→L299 (Đúng) | U041-WB-02 |
| 4 | L298→L305 (Sai) | U041-WB-02, U041-WB-01, U041-WB-04, U041-WB-03 |
| 5 | L299→L300 (Đúng) | U041-WB-02 |
| 6 | L299→L303 (Sai) | U041-WB-02 |
| 7 | L305→L306 (Đúng) | U041-WB-02 |
| 8 | L305→L312 (Sai) | U041-WB-01, U041-WB-04, U041-WB-03 |
| 9 | L306→L307 (Đúng) | U041-WB-02 |
| 10 | L306→L310 (Sai) | U041-WB-02 |
| 11 | L312→L313 (Đúng) | U041-WB-03 |
| 12 | L312→L329 (Sai) | U041-WB-01, U041-WB-04 |
| 13 | L313→L314 (Đúng) | U041-WB-03 |
| 14 | L313→L315 (Sai) | U041-WB-03 |
| 15 | L329→L330 (Đúng) | U041-WB-01 |
| 16 | L329→thoát hàm (Sai) | U041-WB-04 |
| 17 | L330→L331 (Đúng) | U041-WB-01 |
| 18 | L330→L332 (Sai) | U041-WB-01 |
| 19 | L337→L338 (Đúng) | U041-WB-01 |
| 20 | L337→L342 (Sai) | U041-WB-01 |
| 21 | L342→L343 (Đúng) | U041-WB-01 |
| 22 | L342→L349 (Sai) | U041-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U041-WB-01 | Kịch bản dựng trong test: profile picture field clean upload branches | assert exc_no_file.value.code == "required"; assert exc_bad_type.value.code == "invalid"; assert exc_big.value.code == "invalid"; … (+3 assert) | L292→L295 (Sai); L298→L305 (Sai); L305→L312 (Sai); L312→L329 (Sai); L329→L330 (Đúng); L330→L331 (Đúng); L330→L332 (Sai); L337→L338 (Đúng); L337→L342 (Sai); L342→L343 (Đúng); L342→L349 (Sai) | Pass |
| U041-WB-02 | Kịch bản dựng trong test: profile picture field clean keep and remove branches | assert optional_field.clean({"action": "keep"}) is None; assert optional_field.clean({"action": "remove"}) is False; assert exc_keep.value.code == "required"; … (+3 assert) | L292→L295 (Sai); L298→L299 (Đúng); L298→L305 (Sai); L299→L300 (Đúng); L299→L303 (Sai); L305→L306 (Đúng); L306→L307 (Đúng); L306→L310 (Sai) | Pass |
| U041-WB-03 | Kịch bản dựng trong test: profile picture field clean select branches | assert exc_upload_only.value.code == "invalid"; assert exc_bad_pk.value.code == "invalid"; assert exc_missing.value.code == "invalid"; … (+2 assert) | L292→L295 (Sai); L298→L305 (Sai); L305→L312 (Sai); L312→L313 (Đúng); L313→L314 (Đúng); L313→L315 (Sai) | Pass |
| U041-WB-04 | Kịch bản dựng trong test: profile picture field clean non dict and unknown action | assert field.clean("not-a-dict") is None; assert field.clean({"action": "unknown"}) is None | L292→L293 (Đúng); L292→L295 (Sai); L298→L305 (Sai); L305→L312 (Sai); L312→L329 (Sai); L329→thoát hàm (Sai) | Pass |

Test tương ứng (pytest node id):

- U041-WB-01: `Unit/bo_test_c2/test_U041_ProfilePictureField_clean.py::test_profile_picture_field_clean_upload_branches`
- U041-WB-02: `Unit/bo_test_c2/test_U041_ProfilePictureField_clean.py::test_profile_picture_field_clean_keep_and_remove_branches`
- U041-WB-03: `Unit/bo_test_c2/test_U041_ProfilePictureField_clean.py::test_profile_picture_field_clean_select_branches`
- U041-WB-04: `Unit/bo_test_c2/test_U041_ProfilePictureField_clean.py::test_profile_picture_field_clean_non_dict_and_unknown_action`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
