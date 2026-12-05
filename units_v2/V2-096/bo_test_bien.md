# V2-096 · `send_state_mail` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/domain/submission.py` (dòng 383–404)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_096_send_state_mail.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``submission.sorted_speakers``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``submission.state``, ``speaker.user_id``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``submission.sorted_speakers`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử `sorted_speakers`: `0` (Biên), `1` (Cận biên), `2` (Cận biên) | Xét biên mạnh (OFAT) |
| ``submission.state`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``speaker.user_id`` | datetime (YYYY-MM-DD HH:MM:SS) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-096-BB-06 | Biên | `len(submission.sorted_speakers) == 0` (vòng lặp 0 lần) | `state=ACCEPTED`, `sorted_speakers=[]` | `send_state_mail(submission)` | Gọi `mail_template_by_role`, 0 lần gọi `render_template_to_mail` và `save_draft` | Đúng như kết quả mong đợi | Pass |
| V2-096-BB-07 | Cận biên | `len(submission.sorted_speakers) == 1` (`0 + 1`, vòng lặp 1 lần) | `state=ACCEPTED`, `sorted_speakers=[spk1(user_id=1)]` | `send_state_mail(submission)` | Gọi `render_template_to_mail` và `save_draft` đúng 1 lần cho `spk1` | Đúng như kết quả mong đợi | Pass |
| V2-096-BB-08 | Cận biên | `len(submission.sorted_speakers) == 2` (`1 + 1`, vòng lặp 2 lần) | `state=ACCEPTED`, `sorted_speakers=[spk1(user_id=1), spk2(user_id=2)]` | `send_state_mail(submission)` | Gọi `render_template_to_mail` và `save_draft` đúng 2 lần cho `spk1`, `spk2` | Đúng như kết quả mong đợi | Pass |
