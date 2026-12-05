# V2-103 · `InfoStep.get_context_data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/flow/steps.py` (dòng 201–216)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_103_InfoStep_get_context_data.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.resource_formset``, ``self._get_stored_resource_files()``, ``self._resources_enabled``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.resource_formset``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.resource_formset` | P1: `None` (falsy); P2: formset truthy có `forms` rỗng; P3: formset truthy có `forms` không rỗng | — | `len(formset.forms)`: 0 (biên), 1, 2 (cận biên) |
| `self._get_stored_resource_files()` | P1: có khóa `f"{form.prefix}-resource"` khớp; P2: không có khóa khớp | — | không có biên |
| `self._resources_enabled` | P1: `False`; P2: `True` | — | không có biên (bool) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-103-BB-01 | `resource_formset`: P1 (`None`); `_resources_enabled`: P1 (`False`) | `super().get_context_data` trả về `{"base": 1}` | `get_context_data(extra="x")` | `{"base": 1, "extra": "x", "resource_formset": None, "resources_enabled": False}`; không có `"force_multipart"` | Đúng như kết quả mong đợi | Pass |
| V2-103-BB-02 | `resource_formset`: P1 (`None`); `_resources_enabled`: P2 (`True`) | `super().get_context_data` trả về `{}` | `get_context_data()` | `result["resources_enabled"] is True`, `result["force_multipart"] is True`, `result["resource_formset"] is None` | Đúng như kết quả mong đợi | Pass |
| V2-103-BB-03 | `resource_formset`: P3; `stored_files`: P1 (khớp khóa); `_resources_enabled`: P2 (`True`) | `form.prefix="resource-0"`, `stored_files={"resource-0-resource": file(name="slides.pdf")}` | `get_context_data()` | `widget.stored_filename == "slides.pdf"`, `result["force_multipart"] is True`, `result["resource_formset"] is formset` | Đúng như kết quả mong đợi | Pass |
| V2-103-BB-04 | `resource_formset`: P3; `stored_files`: P2 (không khớp khóa); `_resources_enabled`: P1 (`False`) | `form.prefix="resource-0"`, `stored_files={}` | `get_context_data()` | `widget.stored_filename is None`, không có `"force_multipart"` | Đúng như kết quả mong đợi | Pass |
| V2-103-BB-05 | `resource_formset`: P2 (`forms=[]`); `_resources_enabled`: P2 (`True`) | `formset` truthy với `forms=[]` | `get_context_data()` | Không lỗi; `result["resource_formset"] is formset`, `result["force_multipart"] is True` | Đúng như kết quả mong đợi | Pass |
