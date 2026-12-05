# V2-085 · `OutboxSend.single_send` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/mails.py` (dòng 164–189)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_085_OutboxSend_single_send.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``get_send_mail_exceptions(request)``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `Truy vấn `queued_mails.get(pk=...)``, ``mail.state``, ``request.headers.get("HX-Request")``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``get_send_mail_exceptions(request)`` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | Số lượng lỗi `len(errors)`: 0, 1, 2 | Xét biên mạnh (OFAT) |
| `Truy vấn `queued_mails.get(pk=...)`` | int / miền có thứ tự | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``mail.state`` | int / miền có thứ tự | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``request.headers.get("HX-Request")`` | date (YYYY-MM-DD) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-085-BB-06 | Biên | `len(errors)` = 0 (min, P1) | `mail.state = DRAFT`, `errors = []`, `headers = {}` | `OutboxSend.single_send(view, request)` | Không có `messages.error`, gọi `send_draft`, ghi `messages.success`, redirect `302` | Đúng như kết quả mong đợi | Pass |
| V2-085-BB-07 | Cận biên | `len(errors)` = 1 (min+1, P2) | `mail.state = DRAFT`, `errors = ["Err 1"]` | `OutboxSend.single_send(view, request)` | Ghi đúng 1 `messages.error("Err 1")`, không gọi `send_draft`, redirect `302` | Đúng như kết quả mong đợi | Pass |
| V2-085-BB-08 | Cận biên | `len(errors)` = 2 (nhiều lỗi, P2) | `mail.state = DRAFT`, `errors = ["Err 1", "Err 2"]` | `OutboxSend.single_send(view, request)` | Ghi đúng 2 `messages.error` (`"Err 1"`, `"Err 2"`), không gọi `send_draft`, redirect `302` | Đúng như kết quả mong đợi | Pass |
