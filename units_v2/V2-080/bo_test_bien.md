# U106 · `EventForm.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/interfaces/forms/event.py` (dòng 191–248)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U106_EventForm___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `get_fonts(instance)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `is_administrator`, `feature_flag show_featured`, `instance.custom_domain`, `settings.LANGUAGES / visible + plugin_locales`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `get_fonts(instance)` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số font: 0, 1, 2 | Xét biên mạnh (OFAT) |
| `is_administrator` | str / độ dài (int) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `feature_flag show_featured` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `instance.custom_domain` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `settings.LANGUAGES / visible + plugin_locales` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U106-BB-04 | Biên | fonts: 0 | get_fonts trả {} | EventForm(instance=event) | 'heading_font' và 'text_font' bị xoá khỏi fields | Đúng như kết quả mong đợi | Pass |
| U106-BB-05 | Biên | fonts: 1 | get_fonts trả {'Roboto':...} | EventForm(instance=event) | heading_font.choices == [('', 'Titillium Web (Default)'), ('Roboto','Roboto')]; text_font.choices == [('', 'Muli (Default)'), ('Roboto','Roboto')]; widget là FontSelect | Đúng như kết quả mong đợi | Pass |
| U106-BB-06 | Cận biên | fonts: 2 | get_fonts trả {'Zilla':..., 'Arial':...} | EventForm(instance=event) | choices sau phần tử mặc định được sắp xếp: [('Arial','Arial'),('Zilla','Zilla')] | Đúng như kết quả mong đợi | Pass |
