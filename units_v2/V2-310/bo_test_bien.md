# U360 · `add_html_below_session_pages` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/receivers.py` (dòng 37–45)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U360_add_html_below_session_pages.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `display_settings['texts']['agenda_session_below']`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `display_settings['texts']['agenda_session_below']` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài: 0, 1, nom | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U360-BB-05 | Biên | độ dài: 1 | texts={'agenda_session_below':'a'} | add_html_below_session_pages(sender=event, request=req, submission=s) | Trả về rich_text('a') (vd '<p>a</p>'), khác '' | Đúng như kết quả mong đợi | Pass |
| U360-BB-06 | Cận biên | độ dài: 2 | texts={'agenda_session_below':'ab'} | add_html_below_session_pages(sender=event, request=req, submission=s) | Trả về rich_text('ab') (vd '<p>ab</p>') | Đúng như kết quả mong đợi | Pass |
