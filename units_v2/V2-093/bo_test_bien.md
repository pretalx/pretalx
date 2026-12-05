# V2-093 · `guess_schedule_version` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/schedule/domain/release.py` (dòng 26–40)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_093_guess_schedule_version.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``event.current_schedule.version``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``event.current_schedule``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``event.current_schedule.version`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài chuỗi/hậu tố: `0` (`""`, `"1."`) và `1` (`"0"`, `"1.0"`); giá trị số hậu tố `0`, `1`, `9`→`10` | Xét biên mạnh (OFAT) |
| ``event.current_schedule`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-093-BB-07 | Biên | `len(version) == 0` (chuỗi rỗng `""`, P4) | `event.current_schedule.version=""` | `guess_schedule_version(event)` | `""` | Đúng như kết quả mong đợi | Pass |
| V2-093-BB-08 | Cận biên | `len(version) == 1` (`0 + 1`, `"0"`, thuần số biên 0, P3) | `event.current_schedule.version="0"` | `guess_schedule_version(event)` | Mong đợi `"1"`; thực tế `"_1"` do rò biến `separator="_"` [NGHI LỖI] | XFAIL (NGHI LỖI: trả về `"_1"` thay vì `"1"`) | XFAIL |
| V2-093-BB-09 | Biên | Độ dài hậu tố sau dấu `.` bằng `0` (`"1."`, P2) | `event.current_schedule.version="1."` | `guess_schedule_version(event)` | `""` | Đúng như kết quả mong đợi | Pass |
| V2-093-BB-10 | Cận biên | Độ dài hậu tố sau dấu `.` bằng `1` (`0 + 1`, giá trị số biên `0`, `"1.0"`, P1) | `event.current_schedule.version="1.0"` | `guess_schedule_version(event)` | `"1.1"` | Đúng như kết quả mong đợi | Pass |
| V2-093-BB-11 | Cận biên | Hậu tố số `9` (tăng số chữ số 1 → 2, `"0.9"`, P1) | `event.current_schedule.version="0.9"` | `guess_schedule_version(event)` | `"0.10"` | Đúng như kết quả mong đợi | Pass |
