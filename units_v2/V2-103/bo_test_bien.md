# V2-103 · `InfoStep.get_context_data` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/cfp/flow/steps.py` (dòng 201–216)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_103_InfoStep_get_context_data.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.resource_formset``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``self._get_stored_resource_files()``, ``self._resources_enabled``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.resource_formset`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `len(formset.forms)`: 0 (biên), 1, 2 (cận biên) | Xét biên mạnh (OFAT) |
| ``self._get_stored_resource_files()`` | int / miền có thứ tự | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``self._resources_enabled`` | bool | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-103-BVA-01 | Biên | `len(formset.forms) = 0` | `formset` truthy với `forms=[]`, `_resources_enabled=False` | `get_context_data()` | Vòng lặp 0 lần; `result["resource_formset"] is formset` | Đúng như kết quả mong đợi | Pass |
| V2-103-BVA-02 | Cận biên | `len(formset.forms) = 1` | `formset` có 1 form (`prefix="r-0"`), `stored_files={"r-0-resource": file("a.pdf")}` | `get_context_data()` | Vòng lặp 1 lần; `forms[0].fields["resource"].widget.stored_filename == "a.pdf"` | Đúng như kết quả mong đợi | Pass |
| V2-103-BVA-03 | Cận biên | `len(formset.forms) = 2` | `formset` có 2 form (`r-0`, `r-1`), chỉ `r-0` có file `"a.pdf"` | `get_context_data()` | Vòng lặp 2 lần; `forms[0]` có `"a.pdf"`, `forms[1]` có `None` | Đúng như kết quả mong đợi | Pass |
