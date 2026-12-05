# V2-128 · `draw_schedule_list` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/agenda/views/ascii.py` (dòng 14–38)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_128_draw_schedule_list.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``data``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``data`` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `len(data)` = 0, 1, 2; số talk trong 1 ngày = 0, 1, 2 | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-128-BB-07 | Biên | `len(data) == 0` (biên dưới vòng lặp ngày) | Danh sách ngày rỗng | `draw_schedule_list([])` | `""` | Đúng như kết quả mong đợi | Pass |
| V2-128-BB-08 | Cận biên | `len(data) == 1` (1 ngày có 1 talk) | 1 ngày với 1 talk hợp lệ | `draw_schedule_list([day1])` | Chuỗi có đúng 1 tiêu đề ngày và 1 dòng talk | Đúng như kết quả mong đợi | Pass |
| V2-128-BB-09 | Cận biên | `len(data) == 2` (2 ngày liên tiếp đều có talk) | 2 ngày 2025-05-01 và 2025-05-02, mỗi ngày 1 talk | `draw_schedule_list([day1, day2])` | Chuỗi có đủ 2 tiêu đề ngày và 2 dòng talk theo thứ tự ngày | Đúng như kết quả mong đợi | Pass |
| V2-128-BB-10 | Biên | `len(talks) == 0` trong 1 ngày | 1 ngày có `rooms=[{"talks": []}]` | `draw_schedule_list([empty_day])` | `""` (bỏ qua ngày không có talk) | Đúng như kết quả mong đợi | Pass |
| V2-128-BB-11 | Cận biên | `len(talks) == 1` trong 1 ngày | 1 ngày có đúng 1 talk | `draw_schedule_list([one_talk_day])` | In tiêu đề ngày và đúng 1 dòng talk | Đúng như kết quả mong đợi | Pass |
| V2-128-BB-12 | Cận biên | `len(talks) == 2` trong 1 ngày | 1 ngày có 2 talk (15:00 và 09:00) | `draw_schedule_list([two_talk_day])` | In tiêu đề ngày và 2 dòng talk đã sắp xếp (09:00 trước 15:00) | Đúng như kết quả mong đợi | Pass |
