# V2-170 · `send_outbox_mails` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/domain/queue.py` (dòng 175–194)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_170_send_outbox_mails.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``mail_pks` (số mail `DRAFT` khớp trong `event.queued_mails`)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``progress``, ``requestor``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``mail_pks` (số mail `DRAFT` khớp trong `event.queued_mails`)` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số lượng mail `DRAFT`: 0 (Biên), 1 (Cận biên), 2 (Cận biên) | Xét biên mạnh (OFAT) |
| ``progress`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``requestor`` | datetime (YYYY-MM-DD HH:MM:SS) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-170-BB-05 | Biên | số mail `DRAFT`: 0 (vòng lặp 0 lần) | `mails = []` | `send_outbox_mails(event=ev, mail_pks=[], progress=cb)` | `{"count": 0}`, `send_draft` và `cb` không được gọi | Đúng như kết quả mong đợi | Pass |
| V2-170-BB-06 | Cận biên | số mail `DRAFT`: 1 (vòng lặp 1 lần) | `mails = [mail1]` | `send_outbox_mails(event=ev, mail_pks=[1], progress=cb)` | `{"count": 1}`, `send_draft` gọi 1 lần, `cb` gọi `[(1, 1)]` | Đúng như kết quả mong đợi | Pass |
| V2-170-BB-07 | Cận biên | số mail `DRAFT`: 2 (vòng lặp 2 lần) | `mails = [mail1, mail2]` | `send_outbox_mails(event=ev, mail_pks=[1, 2], progress=cb)` | `{"count": 2}`, `send_draft` gọi 2 lần, `cb` gọi `[(1, 2), (2, 2)]` | Đúng như kết quả mong đợi | Pass |
