# V2-305 · `WriteSessionMailForm.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/interfaces/forms/compose.py` (dòng 116–139)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_305_WriteSessionMailForm___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``event.locales``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``filtered_submissions``, ``has_filters``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``event.locales`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `len(event.locales)`: 0 (dưới biên), 1 (biên ngưỡng `> 1`), 2 (cận biên `1 + 1`) | Xét biên mạnh (OFAT) |
| ``filtered_submissions`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``has_filters`` | bool | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-305-BB-03 | Cận biên | `len(event.locales) = 0` (`1 - 1`, P1) | `event.locales = []`, `subject.help_text = ""` ban đầu | `WriteSessionMailForm.__init__(form, event=event)` | `subject.help_text == ""` (không gán hướng dẫn đa ngôn ngữ) | Đúng như kết quả mong đợi | Pass |
| V2-305-BB-04 | Biên | `len(event.locales) = 1` (biên ngưỡng `> 1`, P1) | `event.locales = ["en"]`, `subject.help_text = ""` ban đầu | `WriteSessionMailForm.__init__(form, event=event)` | `subject.help_text == ""` (không gán hướng dẫn đa ngôn ngữ) | Đúng như kết quả mong đợi | Pass |
| V2-305-BB-05 | Cận biên | `len(event.locales) = 2` (`1 + 1`, P2) | `event.locales = ["en", "de"]`, `subject.help_text = ""` ban đầu | `WriteSessionMailForm.__init__(form, event=event)` | `subject.help_text` được gán chuỗi hướng dẫn đa ngôn ngữ | Đúng như kết quả mong đợi | Pass |
