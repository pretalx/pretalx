# V2-154 · `remap_filters` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/receivers.py` (dòng 86–92)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_154_remap_filters.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``filters``, ``**maps``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``filters``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `filters` | P1: dict rỗng `{}` → `{}`; P2: dict có phần tử ánh xạ thành công (cả `new_param` và `new_values` đều khác rỗng) → giữ lại trong kết quả; P3: dict có phần tử ánh xạ ra `new_param` falsy (VD: `question_<pk>` không có trong `question_map`) hoặc `new_values` rỗng (VD: `track` không khớp `track_map`) → bị loại bỏ | Không có | số phần tử của `filters`: 0 (rỗng), 1 (1 phần tử), 2 (nhiều phần tử) |
| `**maps` | P1: các bảng ánh xạ `track_map`, `submission_type_map`, `tag_map`, `question_map`, `option_map` chứa khóa khớp; P2: các bảng ánh xạ rỗng (không khớp) | Không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-154-BB-01 | `filters`: P1 (`{}`); `maps`: P2 | Các map rỗng | `remap_filters({}, **maps)` | `{}` | Đúng như kết quả mong đợi | Pass |
| V2-154-BB-02 | `filters`: P2; `maps`: P1 | `track_map={1: obj(pk=10)}` | `remap_filters({'track': ['1']}, **maps)` | `{'track': ['10']}` | Đúng như kết quả mong đợi | Pass |
| V2-154-BB-03 | `filters`: P3 (`new_values` rỗng); `maps`: P2 | `track_map={}` | `remap_filters({'track': ['99']}, **maps)` | `{}` | Đúng như kết quả mong đợi | Pass |
| V2-154-BB-04 | `filters`: P3 (`new_param` là `None`); `maps`: P2 | `question_map={}` | `remap_filters({'question_5': ['yes']}, **maps)` | `{}` | Đúng như kết quả mong đợi | Pass |
| V2-154-BB-05 | `filters`: P2 + P3 kết hợp; `maps`: P1 | `track_map={1: obj(pk=10)}`, `tag_map={}` | `remap_filters({'track': ['1'], 'tags': ['99'], 'state': ['accepted']}, **maps)` | `{'track': ['10'], 'state': ['accepted']}` | Đúng như kết quả mong đợi | Pass |
