# U326 · `_save_image_as_webp` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/image.py` (dòng 76–103)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U326_save_image_as_webp.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| tên file hiện tại trong DB (current_name) so với source.name | P1: bằng nhau → lưu, True | P2: khác (file mới được tải lên) → xoá file vừa lưu, False; P3: instance đã bị xoá (None) → False | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U326-BB-01 | tên file hiện tại trong DB (current_name) so với source.name: P1 | Event có logo 'img/a.png' trong DB; source=event.logo; img PIL RGB 10x10 | _save_image_as_webp(img, event.logo, 'a.webp', source=event.logo) | Trả về True; img.save gọi với format='WEBP', quality=95, method=6, lossless=False; DB cập nhật logo='.../a.webp' qua save(update_fields=['logo']) | Đúng như kết quả mong đợi | Pass |
| U326-BB-02 | tên file hiện tại trong DB (current_name) so với source.name: P2 | Như trên nhưng trước khi gọi đổi DB logo thành 'img/b.png' | _save_image_as_webp(img, event.logo, 'a.webp', source=event.logo) | Trả về False; file webp vừa ghi bị storage.delete; DB vẫn là 'img/b.png' | Đúng như kết quả mong đợi | Pass |
| U326-BB-03 | tên file hiện tại trong DB (current_name) so với source.name: P3 | instance đã bị xoá khỏi DB | _save_image_as_webp(img, event.logo, 'a.webp', source=event.logo) | Trả về False; file webp vừa ghi bị xoá; không ném ngoại lệ | Đúng như kết quả mong đợi | Pass |
