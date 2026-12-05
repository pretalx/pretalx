# V2-171 · `delivery_text` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/domain/render.py` (dòng 198–207)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_171_delivery_text.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``mail.event.mail_settings["signature"]``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``mail.event``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``mail.event.mail_settings["signature"]`` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài chuỗi `signature`: 0 ký tự (`""`, Biên) vs 1 ký tự (`"a"`, Cận biên); tiền tố: `"-- "` (3 ký tự, Biên) vs `"--"` (2 ký tự, Cận biên) | Xét biên mạnh (OFAT) |
| ``mail.event`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-171-BB-06 | Biên | `signature`: độ dài 0 (`""`) | Không có | `mail(text="Hi", event=Event(signature=""))` | `"Hi"` | Đúng như kết quả mong đợi | Pass |
| V2-171-BB-07 | Cận biên | `signature`: độ dài 1 (`"a"`) | Không có | `mail(text="Hi", event=Event(signature="a"))` | `"Hi\n-- \na"` | Đúng như kết quả mong đợi | Pass |
| V2-171-BB-08 | Cận biên | `signature`: tiền tố `"--"` (2 ký tự, thiếu dấu cách cuối) | Không có | `mail(text="Hi", event=Event(signature="--"))` | `"Hi\n-- \n--"` | Đúng như kết quả mong đợi | Pass |
| V2-171-BB-09 | Biên | `signature`: tiền tố `"-- "` (3 ký tự, nhưng `.strip()` xóa dấu cách cuối nên `startswith("-- ")` là `False`) | Không có | `mail(text="Hi", event=Event(signature="-- "))` | `"Hi\n-- \n-- "` | Đúng như kết quả mong đợi | Pass |
| V2-171-BB-10 | Cận biên | `signature`: `"-- x"` (4 ký tự, sau `.strip()` bắt đầu bằng `"-- "`) | Không có | `mail(text="Hi", event=Event(signature="-- x"))` | `"Hi\n-- x"` | Đúng như kết quả mong đợi | Pass |
