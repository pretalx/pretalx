# U052 · `process_image` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/image.py` (dòng 124–184)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U052_process_image.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| kết quả load_img(image) | P1: ảnh PIL hợp lệ | P2: ném exception → giữ file, log; P3: None (không nhận dạng)  | không có biên số – chỉ phân hoạch |
| image.field (khi P3) | P1: FileField thường → giữ nguyên | P2: ImageField → xoá ảnh + thumbnail | không có biên số – chỉ phân hoạch |
| kích thước ảnh so với IMAGE_DEFAULT_MAX (1920x1080) | P1: <= max → giữ kích thước; P2: > max → thu nhỏ giữ tỉ lệ | - | width: 1919, 1920, 1921 (height nhỏ); height: 1079, 1080, 1081 |
| EXIF Orientation | P1: 1-4/không có → max (1920,1080); P2: 5,6,7,8 → đảo max (1080,1920) | - | 4, 5, 8, 9 |
| _save_image_as_webp trả về | P1: True → xoá file gốc nếu đuôi khác | P2: False → dừng | không có biên số – chỉ phân hoạch |
| đuôi file gốc | P1: khác .webp → unlink file gốc; P2: đã .webp → không unlink | - | không có biên số – chỉ phân hoạch |
| generate_thumbnail | P1: False; P2: True → create_thumbnail cho 'tiny','default' | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U052-BB-01 | kết quả load_img(image): P1; kích thước ảnh so với IMAGE_DEFAULT_MAX (1920x1080): P1; EXIF Orientation: P1; _save_image_as_webp trả về: P1; đuôi file gốc: P1; generate_thumbnail: P1 | Event.logo là ảnh PNG 'a.png' 800x600, không EXIF; mock create_thumbnail | process_image(image=event.logo) | Lưu 'a.webp' kích thước 800x600; file gốc 'a.png' bị unlink; create_thumbnail không được gọi | Đúng như kết quả mong đợi | Pass |
| U052-BB-02 | kết quả load_img(image): P1; kích thước ảnh so với IMAGE_DEFAULT_MAX (1920x1080): P2; EXIF Orientation: P2; _save_image_as_webp trả về: P1; đuôi file gốc: P2; generate_thumbnail: P2 | Event.logo là file 'a.webp' 3000x2000 lưu ngang, EXIF Orientation=6; mock create_thumbnail | process_image(image=event.logo, generate_thumbnail=True) | thumbnail với max đảo (1080,1920) → 1080x720, rồi exif_transpose → ảnh dọc 720x1080; Path.unlink không gọi với file gốc (save_path == path); create_thumbnail gọi 2 lần: (image,'tiny',processed_img=img) và (image,'default',processed_img=img) | Đúng như kết quả mong đợi | Pass |
| U052-BB-03 | kết quả load_img(image): P2 | mock load_img ném OSError | process_image(image=<Event.logo 'a.png'>) | Trả về None; logger.exception 'Failed to process image ...'; file và DB không đổi | Đúng như kết quả mong đợi | Pass |
| U052-BB-04 | kết quả load_img(image): P3; image.field (khi P3): P1 | Answer.answer_file (FileField) là file không phải ảnh; load_img→None | process_image(image=answer.answer_file) | Trả về None; file không bị xoá | Đúng như kết quả mong đợi | Pass |
| U052-BB-05 | kết quả load_img(image): P3; image.field (khi P3): P2 | ProfilePicture có avatar + avatar_thumbnail + avatar_thumbnail_tiny; load_img→None | process_image(image=pic.avatar) | avatar, avatar_thumbnail, avatar_thumbnail_tiny bị delete(save=False); instance.save(update_fields=['avatar','avatar_thumbnail','avatar_thumbnail_tiny']) | Đúng như kết quả mong đợi | Pass |
| U052-BB-06 | kết quả load_img(image): P3; image.field (khi P3): P2 (xoá lỗi) | như trên nhưng field.delete ném Exception | process_image(image=pic.avatar) | Không ném ra ngoài; logger.exception 'Failed to delete undecodable image ...' | Đúng như kết quả mong đợi | Pass |
| U052-BB-07 | _save_image_as_webp trả về: P2 | ảnh hợp lệ; mock _save_image_as_webp → False | process_image(image=event.logo, generate_thumbnail=True) | Trả về None; file gốc không bị unlink; create_thumbnail không được gọi | Đúng như kết quả mong đợi | Pass |
