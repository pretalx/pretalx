# V2-179 · `MailDelete.post` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/mails.py` (dòng 250–276)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_179_MailDelete_post.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.queryset` (số lượng mail `mail_count`)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``self.action_back_url``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.queryset` (số lượng mail `mail_count`)` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `mail_count`: 0 (biên rỗng), 1 (cận biên số ít), 2 (cận biên số nhiều) | Xét biên mạnh (OFAT) |
| ``self.action_back_url`` | str / độ dài (int) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-179-BB-04 | Biên | `mail_count == 0` (min=0, rỗng) | `self.action_back_url="/back/"` | `self.queryset=[]` | `messages.error`, không gọi `messages.success`, redirect `"/back/"` | Đúng như kết quả mong đợi | Pass |
| V2-179-BB-05 | Cận biên | `mail_count == 1` (`min+1`, biên số ít) | `self.action_back_url="/back/"` | `self.queryset=[m1]` | Xóa 1 mail, `messages.success(..., "The email has been discarded.")`, redirect `"/back/"` | Đúng như kết quả mong đợi | Pass |
| V2-179-BB-06 | Cận biên | `mail_count == 2` (`min+2`, biên số nhiều) | `self.action_back_url="/back/"` | `self.queryset=[m1, m2]` | Xóa 2 mail, `messages.success(..., "2 emails have been discarded.")`, redirect `"/back/"` | Đúng như kết quả mong đợi | Pass |
