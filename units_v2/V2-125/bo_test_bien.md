# V2-125 · `copy_slot` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/schedule/domain/slot.py` (dòng 66–75)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_125_copy_slot.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``slot._meta.fields``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``schedule``, ``save``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``slot._meta.fields`` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử `slot._meta.fields`: 0, 1, 2 | Xét biên mạnh (OFAT) |
| ``schedule`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``save`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-125-BB-05 | Biên | số phần tử `slot._meta.fields`: 0 (min, vòng lặp 0 lần) | `fields=[]` | `copy_slot(slot, schedule=target, save=False)` | `new_slot.schedule is target`, không sao chép thêm thuộc tính nào | Đúng như kết quả mong đợi | Pass |
| V2-125-BB-06 | Cận biên | số phần tử `slot._meta.fields`: 1 (min+1, vòng lặp 1 lần) | `fields=[room]` | `copy_slot(slot, schedule=target, save=False)` | Sao chép đúng 1 thuộc tính `room_id` | Đúng như kết quả mong đợi | Pass |
| V2-125-BB-07 | Cận biên | số phần tử `slot._meta.fields`: 2 (vòng lặp 2 lần: 1 bỏ qua + 1 sao chép) | `fields=[id, room]` | `copy_slot(slot, schedule=target, save=False)` | Bỏ qua `id`, sao chép `room_id` | Đúng như kết quả mong đợi | Pass |
