# V2-140 · `InfoStep.is_valid` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/cfp/flow/steps.py` (dòng 163–185)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_140_InfoStep_is_valid.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.request.POST``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``super().is_valid()``, ``self._resources_enabled``, ``self.resource_formset.is_valid()``, ``self.set_formset_files(formset)``, ``self._resources_required` & `_formset_has_resources``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.request.POST`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số khóa trong `POST`: 0 (biên dưới), 1, 2 | Xét biên mạnh (OFAT) |
| ``super().is_valid()`` | bool | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``self._resources_enabled`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``self.resource_formset.is_valid()`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``self.set_formset_files(formset)`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``self._resources_required` & `_formset_has_resources`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-140-BB-07 | Biên | `len(request.POST) = 0` (min, vòng lặp lọc 0 phần tử) | `_resources_enabled=True`, `POST={}`, `form_valid=True`, `formset_valid=True`, `required=False` | `step.is_valid()` | Trả về `True`; `cfp_session["data"]["info__resources"] == {}` | Đúng như kết quả mong đợi | Pass |
| V2-140-BB-08 | Cận biên | `len(request.POST) = 1` (min+1, 1 khóa `"resource-0-desc"`) | `_resources_enabled=True`, `POST={"resource-0-desc": "slides"}`, `required=False` | `step.is_valid()` | Trả về `True`; `info__resources == {"resource-0-desc": "slides"}` | Đúng như kết quả mong đợi | Pass |
| V2-140-BB-09 | Cận biên | `len(request.POST) = 2` (min+2, 1 khóa `"resource-"` + 1 khóa khác) | `_resources_enabled=True`, `POST={"resource-0-desc": "slides", "other": "ignore"}`, `required=False` | `step.is_valid()` | Trả về `True`; `info__resources == {"resource-0-desc": "slides"}` | Đúng như kết quả mong đợi | Pass |
