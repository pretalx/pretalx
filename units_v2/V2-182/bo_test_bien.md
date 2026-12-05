# U216 · `ReviewSubmission.post` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/review.py` (dòng 693–706)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U216_ReviewSubmission_post.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `session['<slug>_ignored_reviews']`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `POST['review_submit']`, `review hiện có của user cho submission`, `số submission chưa review còn lại`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `session['<slug>_ignored_reviews']` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử: 0, 1 | Xét biên mạnh (OFAT) |
| `POST['review_submit']` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `review hiện có của user cho submission` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `số submission chưa review còn lại` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U216-BB-07 | Biên | review_submit: A2; ignored_reviews: I1 / 0 phần tử (min) | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review | POST review_submit=skip_for_now trên ABC, session trống | session['conf_ignored_reviews']=[10]; 302 tới DEF.orga_urls.reviews | Đúng như kết quả mong đợi | Pass |
| U216-BB-08 | Cận biên | review_submit: A2; ignored_reviews: I2 / 1 phần tử (min+1) | event slug 'conf'; reviewer U; submission ABC (pk=10) và DEF (pk=11) chưa review; session['conf_ignored_reviews']=[11]; thêm GHI (pk=12) chưa review | POST skip_for_now trên ABC | Danh sách gồm [11, 10]; 302 tới GHI.orga_urls.reviews | Đúng như kết quả mong đợi | Pass |
