# V2-046 · `InfoStep.get_resource_formset` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/cfp/flow/steps.py` (dòng 106–132)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_046_InfoStep_get_resource_formset.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self._get_stored_resource_files()``, ``self.cfp_session["data"]["info__resources"]``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``self._resources_enabled``, ``submission``, ``from_storage``, ``self.request.method``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self._get_stored_resource_files()`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số lượng file lưu tạm: 0, 1, 2 | Xét biên mạnh (OFAT) |
| ``self.cfp_session["data"]["info__resources"]`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử `stored`: 0 vs 1 | Xét biên mạnh (OFAT) |
| ``self._resources_enabled`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``submission`` | int / miền có thứ tự | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``from_storage`` | bool | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``self.request.method`` | int / miền có thứ tự | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-046-BB-06 | Biên | `stored_files` có 0 phần tử (`{}`) | POST, `FILES={"a": "v1"}`, `_get_stored_resource_files() == {}` | `submission=None, from_storage=False` | Formset với `files={"a": "v1"}` (vòng lặp 0 lần) | Đúng như kết quả mong đợi | Pass |
| V2-046-BB-07 | Cận biên | `stored_files` có 1 phần tử | POST, `FILES={}`, `_get_stored_resource_files() == {"f1": "v1"}` | `submission=None, from_storage=False` | Formset với `files={"f1": "v1"}` (vòng lặp 1 lần) | Đúng như kết quả mong đợi | Pass |
| V2-046-BB-08 | Cận biên | `stored_files` có 2 phần tử | POST, `FILES={}`, `_get_stored_resource_files() == {"f1": "v1", "f2": "v2"}` | `submission=None, from_storage=False` | Formset với `files={"f1": "v1", "f2": "v2"}` (vòng lặp 2 lần) | Đúng như kết quả mong đợi | Pass |
| V2-046-BB-09 | Biên | `cfp_session["data"]["info__resources"]` có 0 phần tử (`{}`) | GET, `cfp_session={"data": {"info__resources": {}}}` | `submission=None, from_storage=False` | Formset không có `data`/`files` | Đúng như kết quả mong đợi | Pass |
| V2-046-BB-10 | Cận biên | `cfp_session["data"]["info__resources"]` có 1 phần tử | GET, `cfp_session={"data": {"info__resources": {"r": "1"}}}` | `submission=None, from_storage=False` | Formset với `data` chứa `"r": "1"` | Đúng như kết quả mong đợi | Pass |
