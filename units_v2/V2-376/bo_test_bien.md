# U387 · `Schedule.previous_schedule` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/schedule/models/schedule.py` (dòng 114–118)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U387_Schedule_previous_schedule.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `self.published`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `các schedule khác của event`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `self.published` | int / miền có thứ tự (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | published của bản khác: self-1s, =self, self+1s | Xét biên mạnh (OFAT) |
| `các schedule khác của event` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U387-BB-03 | Biên | published khác = self | v1.published == v2.published | v2.previous_schedule | None (published__lt nghiêm ngặt) | Đúng như kết quả mong đợi | Pass |
| U387-BB-04 | Cận biên | published khác = self-1s | v1.published = v2.published - 1s | v2.previous_schedule | v1 | Đúng như kết quả mong đợi | Pass |
| U387-BB-05 | Cận biên | published khác = self+1s | v1.published = v2.published + 1s (không bản nào khác) | v2.previous_schedule | None | Đúng như kết quả mong đợi | Pass |
