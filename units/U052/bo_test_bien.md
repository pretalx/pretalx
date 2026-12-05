# U052 · `process_image` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/image.py` (dòng 124–184)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U052_process_image.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U052-BB-08 | Biên | kích thước ảnh so với IMAGE_DEFAULT_MAX (1920x1080): P1 / width 1920 | ảnh 1920x500, không EXIF | process_image(image=event.logo) | Kích thước giữ 1920x500 | Đúng như kết quả mong đợi | Pass |
| U052-BB-09 | Biên | EXIF Orientation: P1 / Orientation 4 | ảnh 3000x2000, EXIF Orientation=4 | process_image(image=event.logo) | Kết quả <= 1920x1080 (max không đảo) | Đúng như kết quả mong đợi | Pass |
| U052-BB-10 | Cận biên | kích thước ảnh so với IMAGE_DEFAULT_MAX (1920x1080): P1 / width 1919 | ảnh PNG 1919x500, không EXIF | process_image(image=event.logo) | File mới 'a.webp' kích thước 1919x500; file 'a.png' bị xoá | Đúng như kết quả mong đợi | Pass |
| U052-BB-11 | Cận biên | kích thước ảnh so với IMAGE_DEFAULT_MAX (1920x1080): P2 / width 1921 | ảnh 1921x500 | process_image(image=event.logo) | Thu nhỏ còn 1920x(≈500) giữ tỉ lệ | Đúng như kết quả mong đợi | Pass |
| U052-BB-12 | Cận biên | kích thước ảnh so với IMAGE_DEFAULT_MAX (1920x1080): P2 / height 1081 | ảnh 800x1081 | process_image(image=event.logo) | Thu nhỏ để height=1080 | Đúng như kết quả mong đợi | Pass |
| U052-BB-13 | Cận biên | EXIF Orientation: P2 / Orientation 5 | ảnh 3000x2000 lưu ngang, EXIF Orientation=5 | process_image(image=event.logo) | thumbnail với max (1080,1920) rồi exif_transpose → ảnh dọc tối đa 1080x1920 | Đúng như kết quả mong đợi | Pass |
