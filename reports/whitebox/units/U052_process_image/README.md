# U052 · `process_image`

**Đã phủ đủ C2: 18/18 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/image.py`](../../../../src/pretalx/common/image.py) dòng 124–184 |
| Độ phức tạp Radon (CC) | 14 |
| CFG | N = 24 nút, E = 32 cạnh |
| V(G) = số quyết định + 1 | 9 + 1 = 10 (= E − N + 2 = 32 − 24 + 2) |
| Nhánh C2 | 18/18 |
| Số test case | 4 |
| File test | [`test_U052_process_image.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U052_process_image.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
124  def process_image(*, image, generate_thumbnail=False):
125      """
126      This function receives an image that has been uploaded, and processes it
127      by reducing its file size and stripping its metadata.
128      All images are converted to WebP.
129      """
130      try:
131          img = load_img(image)
132      except Exception:  # noqa: BLE001 -- worker must not crash
133          # We keep the file rather than deleting user data, but we only ever
134          # serve it as image data type to be safe against e.g. XSS.
135          logger.exception("Failed to process image %s, leaving it in place", image.name)
136          return
137      if not img:
138          if not isinstance(image.field, models.ImageField):
139              return
140          # An image was loaded successfully but is empty / not in an allowed
141          # format, so we delete it.
142          instance = image.instance
143          fields = [image]
144          update_fields = [image.field.name]
145          for size in THUMBNAIL_SIZES:
146              thumbnail_field_name = get_thumbnail_field_name(image, size)
147              try:
148                  instance._meta.get_field(thumbnail_field_name)
149              except FieldDoesNotExist:
150                  continue
151              thumbnail = getattr(instance, thumbnail_field_name)
152              if thumbnail:
153                  fields.append(thumbnail)
154                  update_fields.append(thumbnail_field_name)
155          try:
156              for field in fields:
157                  field.delete(save=False)
158              instance.save(update_fields=update_fields)
159          except Exception:
160              logger.exception("Failed to delete undecodable image %s", image.name)
161          return
162      from PIL import ExifTags, Image, ImageOps  # noqa: PLC0415 -- slow import
163  
164      # We downscale FIRST and then operate on the smaller image to prevent memory issues
165      max_size = (settings.IMAGE_DEFAULT_MAX_WIDTH, settings.IMAGE_DEFAULT_MAX_HEIGHT)
166      if img.getexif().get(ExifTags.Base.Orientation) in (5, 6, 7, 8):
167          max_size = max_size[::-1]
168      img.thumbnail(max_size, resample=Image.Resampling.LANCZOS)
169      ImageOps.exif_transpose(img, in_place=True)
170  
171      # Overwrite the original image with the processed, converted image
172      path = Path(image.path)
173      save_path = path.with_suffix(".webp")
174  
175      image_field = getattr(image.instance, image.field.name)
176      if not _save_image_as_webp(img, image_field, save_path.name, source=image):
177          return
178      if save_path != path:
179          with suppress(Exception):
180              path.unlink()
181  
182      if generate_thumbnail:
183          for size in THUMBNAIL_SIZES:
184              create_thumbnail(image, size, processed_img=img)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L130–138: if not isinstance(image.field, models.ImageField)"}
  B2["L139: return"]
  B3["L142–144: instance = image.instance … update_fields = [image.field.…"]
  B4{"L145: for size in THUMBNAIL_SIZES"}
  B5{"L146–152: if thumbnail"}
  B6["L149–150: except FieldDoesNotExist: … continue"]
  B7["L153–154: fields.append(thumbnail) … update_fields.append(thumbnai…"]
  B8["L155: try:"]
  B9{"L156: for field in fields"}
  B10["L157: field.delete(save=False)"]
  B11["L158: instance.save(update_fields=update_fields)"]
  B12["L159–160: except Exception: … logger.exception(#quot;Failed…"]
  B13["L161: return"]
  B14{"L165–166: if img.getexif().get(ExifTags.Base.Orientation) in (5, 6, 7…"}
  B15["L167: max_size = max_size[::-1]"]
  B16{"L168–176: if not _save_image_as_webp(img, image_field, save_path.name…"}
  B17["L177: return"]
  B18{"L178: if save_path != path"}
  B19["L179–180: with suppress(Exception): … path.unlink()"]
  B20{"L182: if generate_thumbnail"}
  B21{"L183: for size in THUMBNAIL_SIZES"}
  B22["L184: create_thumbnail(image, size, processed_img=img)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> B4
  B4 -- lặp --> B5
  B4 -- thoát vòng lặp --> B8
  B5 -- Sai --> B4
  B5 -- Đúng --> B7
  B6 --> B4
  B7 --> B4
  B8 --> B9
  B9 -- lặp --> B10
  B9 -- thoát vòng lặp --> B11
  B10 --> B9
  B11 --> B13
  B12 --> B13
  B13 --> EXIT
  B14 -- Đúng --> B15
  B14 -- Sai --> B16
  B15 --> B16
  B16 -- Đúng --> B17
  B16 -- Sai --> B18
  B17 --> EXIT
  B18 -- Đúng --> B19
  B18 -- Sai --> B20
  B19 --> B20
  B20 -- Đúng --> B21
  B20 -- Sai --> EXIT
  B21 -- lặp --> B22
  B21 -- thoát vòng lặp --> EXIT
  B22 --> B21
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L138→L139 (Đúng) | U052-WB-04 |
| 2 | L138→L142 (Sai) | U052-WB-01 |
| 3 | L145→L146 (lặp) | U052-WB-01 |
| 4 | L145→L155 (thoát vòng lặp) | U052-WB-01 |
| 5 | L152→L145 (Sai) | U052-WB-01 |
| 6 | L152→L153 (Đúng) | U052-WB-01 |
| 7 | L156→L157 (lặp) | U052-WB-01 |
| 8 | L156→L158 (thoát vòng lặp) | U052-WB-01 |
| 9 | L166→L167 (Đúng) | U052-WB-02 |
| 10 | L166→L168 (Sai) | U052-WB-03 |
| 11 | L176→L177 (Đúng) | U052-WB-03 |
| 12 | L176→L178 (Sai) | U052-WB-03, U052-WB-02 |
| 13 | L178→L179 (Đúng) | U052-WB-02 |
| 14 | L178→L182 (Sai) | U052-WB-03 |
| 15 | L182→L183 (Đúng) | U052-WB-02 |
| 16 | L182→thoát hàm (Sai) | U052-WB-03 |
| 17 | L183→L184 (lặp) | U052-WB-02 |
| 18 | L183→thoát hàm (thoát vòng lặp) | U052-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U052-WB-01 | Kịch bản dựng trong test: deletes unidentified image and thumbnails | assert deleted == ["avatar", "default"]; assert saved == [["avatar", "avatar_thumbnail"]] | L138→L142 (Sai); L145→L146 (lặp); L145→L155 (thoát vòng lặp); L152→L145 (Sai); L152→L153 (Đúng); L156→L157 (lặp); L156→L158 (thoát vòng lặp) | Pass |
| U052-WB-02 | Kịch bản dựng trong test: rotates exif saves webp unlinks and creates thumbnails | assert calls == [("thumbnail", expected_swapped)]; assert not src.exists(); assert thumbs == ["default"] | L166→L167 (Đúng); L176→L178 (Sai); L178→L179 (Đúng); L182→L183 (Đúng); L183→L184 (lặp); L183→thoát hàm (thoát vòng lặp) | Pass |
| U052-WB-03 | Kịch bản dựng trong test: returns early when save fails and skips unlink for webp | assert thumbs == []; assert src_webp.exists(); assert calls[0][1] == ( image_mod.settings.IMAGE_DEFAULT_MAX_WIDTH, image_mod.settings.IMAGE_DEFAULT_MAX_HEIGHT, ) | L166→L168 (Sai); L176→L177 (Đúng); L176→L178 (Sai); L178→L182 (Sai); L182→thoát hàm (Sai) | Pass |
| U052-WB-04 | Kịch bản dựng trong test: returns when unidentified and not image field | assert image_mod.process_image(image=image) is None | L138→L139 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U052-WB-01: `Unit/bo_test_c2/test_U052_process_image.py::test_process_image_deletes_unidentified_image_and_thumbnails`
- U052-WB-02: `Unit/bo_test_c2/test_U052_process_image.py::test_process_image_rotates_exif_saves_webp_unlinks_and_creates_thumbnails`
- U052-WB-03: `Unit/bo_test_c2/test_U052_process_image.py::test_process_image_returns_early_when_save_fails_and_skips_unlink_for_webp`
- U052-WB-04: `Unit/bo_test_c2/test_U052_process_image.py::test_process_image_returns_when_unidentified_and_not_image_field`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
