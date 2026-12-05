# V2-307 · `MailTemplate.clean` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/models/templates.py` (dòng 102–116)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_307_MailTemplate_clean.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.text``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``self.event_id``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.text`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài `len(self.text)`: 0 (`""`, biên bỏ qua), 1 (`"a"`, cận biên kiểm tra) | Xét biên mạnh (OFAT) |
| ``self.event_id`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-307-BB-05 | Biên | `len(self.text) = 0` (`""`, P1) | `tmpl.text=""`, `tmpl.event_id=1` | `tmpl.clean()` | Bỏ qua `validate_text_no_empty_links`, trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-307-BB-06 | Cận biên | `len(self.text) = 1` (`"a"`, `0 + 1`, P2) | `tmpl.text="a"`, `tmpl.event_id=1` | `tmpl.clean()` | Gọi `validate_text_no_empty_links` đúng 1 lần, trả về `None` | Đúng như kết quả mong đợi | Pass |
