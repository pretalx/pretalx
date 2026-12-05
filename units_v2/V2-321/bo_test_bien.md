# U287 · `TestMailView.post` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/admin.py` (dòng 69–106)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U287_TestMailView_post.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `len(settings.ADMINS)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `kết quả task_send_transient`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `len(settings.ADMINS)` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | 0 (min-1), 1 (min), 2 (min+1) | Xét biên mạnh (OFAT) |
| `kết quả task_send_transient` | datetime (YYYY-MM-DD HH:MM:SS) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U287-BB-06 | Biên | ADMINS: 1 | ADMINS=['a@x.org']; task mock thành công | POST | task_send_transient.apply gọi với to=['a@x.org']; messages.success 'Test email sent successfully to: a@x.org'; redirect admin.dashboard | Đúng như kết quả mong đợi | Pass |
| U287-BB-07 | Cận biên | ADMINS: 2 | ADMINS=['a@x.org','b@x.org']; task thành công | POST | messages.success '... to: a@x.org, b@x.org' | Đúng như kết quả mong đợi | Pass |
