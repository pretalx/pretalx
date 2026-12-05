# V2-154 · `remap_filters` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/receivers.py` (dòng 86–92)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_154_remap_filters.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``filters``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``**maps``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``filters`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử của `filters`: 0 (rỗng), 1 (1 phần tử), 2 (nhiều phần tử) | Xét biên mạnh (OFAT) |
| ``**maps`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-154-BB-06 | Biên | `len(filters) = 0` (min, vòng lặp 0 lần) | Các map rỗng | `remap_filters({}, **maps)` | `{}` | Đúng như kết quả mong đợi | Pass |
| V2-154-BB-07 | Cận biên | `len(filters) = 1` (min+1, vòng lặp 1 lần) | `track_map={1: obj(pk=10)}` | `remap_filters({'track': ['1']}, **maps)` | `{'track': ['10']}` | Đúng như kết quả mong đợi | Pass |
| V2-154-BB-08 | Cận biên | `len(filters) = 2` (nhiều phần tử, vòng lặp 2 lần) | `track_map={1: obj(pk=10)}`, `tag_map={2: obj(pk=20)}` | `remap_filters({'track': ['1'], 'tags': ['2']}, **maps)` | `{'track': ['10'], 'tags': ['20']}` | Đúng như kết quả mong đợi | Pass |
