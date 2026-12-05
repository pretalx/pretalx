# V2-102 · `FormFlowStep.get_form` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/cfp/flow/base.py` (dòng 157–178)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_102_FormFlowStep_get_form.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.get_files()` (`stored_files`)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``from_storage``, ``self.request.method``, ``self.get_form_data()``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.get_files()` (`stored_files`)` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử `stored_files` trong nhánh POST: 0 (biên), 1, 2 (cận biên) | Xét biên mạnh (OFAT) |
| ``from_storage`` | bool | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``self.request.method`` | int / miền có thứ tự | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``self.get_form_data()`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-102-BVA-01 | Biên | `len(stored_files) = 0` | `request.method='POST'`, `request.FILES={}`, `stored_files={}` | `get_form(from_storage=False)` | Vòng lặp 0 lần; `form_class` nhận `files={}` | Đúng như kết quả mong đợi | Pass |
| V2-102-BVA-02 | Cận biên | `len(stored_files) = 1` | `request.method='POST'`, `request.FILES={}`, `stored_files={'f1': file1}`, `_is_cleared=False` | `get_form(from_storage=False)` | Vòng lặp 1 lần; `form_class` nhận `files={'f1': file1}` | Đúng như kết quả mong đợi | Pass |
| V2-102-BVA-03 | Cận biên | `len(stored_files) = 2` | `request.method='POST'`, `request.FILES={}`, `stored_files={'f1': file1, 'f2': file2}`, `_is_cleared=False` | `get_form(from_storage=False)` | Vòng lặp 2 lần; `form_class` nhận `files={'f1': file1, 'f2': file2}` | Đúng như kết quả mong đợi | Pass |
