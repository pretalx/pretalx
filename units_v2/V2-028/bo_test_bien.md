# V2-028 · `UploadView.post` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/api/views/upload.py` (dòng 56–88)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_028_UploadView_post.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``file_obj.size``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``request.auth.has_any_write_permission()``, ``request.data["file"]``, ``file_obj.content_type``, ``file_obj.name` (phần mở rộng)`, `Nội dung ảnh (khi là `IMAGE_UPLOAD_TYPES`)`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``file_obj.size`` | int / miền có thứ tự (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `limit - 1`, `limit`, `limit + 1` | Xét biên mạnh (OFAT) |
| ``request.auth.has_any_write_permission()`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``request.data["file"]`` | int / miền có thứ tự | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``file_obj.content_type`` | str / độ dài (int) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``file_obj.name` (phần mở rộng)` | int / miền có thứ tự | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `Nội dung ảnh (khi là `IMAGE_UPLOAD_TYPES`)` | date (YYYY-MM-DD) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-028-BB-09 | Cận biên | `file_obj.size = limit - 1` (`999`) | `FILE_UPLOAD_DEFAULT_LIMIT = 1000`, PDF hợp lệ | `size = 999` | `Response({"id": "file:..."}, status=201)` | Đúng như kết quả mong đợi | Pass |
| V2-028-BB-10 | Biên | `file_obj.size = limit` (`1000`, max hợp lệ) | `FILE_UPLOAD_DEFAULT_LIMIT = 1000`, PDF hợp lệ | `size = 1000` | `Response({"id": "file:..."}, status=201)` | Đúng như kết quả mong đợi | Pass |
| V2-028-BB-11 | Cận biên | `file_obj.size = limit + 1` (`1001`, vượt giới hạn) | `FILE_UPLOAD_DEFAULT_LIMIT = 1000`, PDF hợp lệ | `size = 1001` | Raise `ValidationError` (cảnh báo kích thước) | Đúng như kết quả mong đợi | Pass |
