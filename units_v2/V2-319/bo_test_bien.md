# V2-319 · `ReviewTable.submissions_reviewed` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 753–758)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_319_ReviewTable_submissions_reviewed.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `self.request_user`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `self.event`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `self.request_user` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `self.request_user.pk`: `0` (biên falsy), `1` (cận biên truthy nhỏ nhất) | Xét biên mạnh (OFAT) |
| `self.event` | int / miền có thứ tự | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-319-BB-04 | Biên | `self.request_user.pk = 0` (biên falsy) | `self.request_user = User(pk=0)`; `self.event = event` | `table.submissions_reviewed` | Trả về `Review.objects.none()`, không gọi `Review.objects.filter` | Đúng như kết quả mong đợi | Pass |
| V2-319-BB-05 | Cận biên | `self.request_user.pk = 1` (biên+1, truthy nhỏ nhất) | `self.request_user = User(pk=1)`; `self.event = event` | `table.submissions_reviewed` | Gọi `Review.objects.filter(user=request_user, submission__event=event).values_list("submission_id", flat=True)` và trả về kết quả | Đúng như kết quả mong đợi | Pass |
