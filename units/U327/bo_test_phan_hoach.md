# U327 · `get_thumbnail_field_name` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/image.py` (dòng 187–191)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U327_get_thumbnail_field_name.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| size | P1: 'default' → không hậu tố; P2: tên khác ('tiny') → hậu tố '_<size>' | P3: '' / chữ hoa 'Default' (không chuẩn) → vẫn ghép hậu tố | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U327-BB-01 | size: P1 | image.field.name='avatar' | size='default' | Trả về 'avatar_thumbnail' | Đúng như kết quả mong đợi | Pass |
| U327-BB-02 | size: P2 | image.field.name='avatar' | size='tiny' | Trả về 'avatar_thumbnail_tiny' | Đúng như kết quả mong đợi | Pass |
| U327-BB-03 | size: P3 (chữ hoa) | image.field.name='logo' | size='Default' | Trả về 'logo_thumbnail_Default' (phân biệt hoa thường) | Đúng như kết quả mong đợi | Pass |
| U327-BB-04 | size: P3 (rỗng) | image.field.name='logo' | size='' | Trả về 'logo_thumbnail_' | Đúng như kết quả mong đợi | Pass |
