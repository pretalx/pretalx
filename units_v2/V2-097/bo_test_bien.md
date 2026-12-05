# V2-097 · `AccessCodeSendForm.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/interfaces/forms/access_code.py` (dòng 58–116)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_097_AccessCodeSendForm___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``instance.tracks.all()``, ``instance.submission_types.all()``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``instance.valid_until``, ``kwargs["initial"]``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``instance.tracks.all()`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số lượng track: `0` (Biên), `1` (Cận biên), `2` (Cận biên) | Xét biên mạnh (OFAT) |
| ``instance.submission_types.all()`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số lượng loại bài: `0` (Biên), `1` (Cận biên), `2` (Cận biên) | Xét biên mạnh (OFAT) |
| ``instance.valid_until`` | datetime (YYYY-MM-DD HH:MM:SS) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``kwargs["initial"]`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-097-BB-05 | Biên | `len(tracks) == 0`, `len(submission_types) == 0` | `valid_until=None` | `tracks=[]`, `submission_types=[]` | Không liệt kê track hay session type; có câu chung `"submit a proposal to our CfP."` | Đúng như kết quả mong đợi | Pass |
| V2-097-BB-06 | Cận biên | `len(tracks) == 1` (`0 + 1`) | `submission_types=[]`, `valid_until=None` | `tracks=[Track("A")]` | Chứa `"track(s): A."` (không có dấu phẩy) | Đúng như kết quả mong đợi | Pass |
| V2-097-BB-07 | Cận biên | `len(tracks) == 2` (`1 + 1`) | `submission_types=[]`, `valid_until=None` | `tracks=[Track("A"), Track("B")]` | Chứa `"track(s): A, B."` (nối bằng `", "`) | Đúng như kết quả mong đợi | Pass |
| V2-097-BB-08 | Cận biên | `len(submission_types) == 1` (`0 + 1`) | `tracks=[]`, `valid_until=None` | `submission_types=[Type("Talk")]` | Chứa `"session type(s): Talk."` (không có dấu phẩy) | Đúng như kết quả mong đợi | Pass |
| V2-097-BB-09 | Cận biên | `len(submission_types) == 2` (`1 + 1`) | `tracks=[]`, `valid_until=None` | `submission_types=[Type("Talk"), Type("Workshop")]` | Chứa `"session type(s): Talk, Workshop."` (nối bằng `", "`) | Đúng như kết quả mong đợi | Pass |
