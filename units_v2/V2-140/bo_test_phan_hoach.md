# V2-140 · `InfoStep.is_valid` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/flow/steps.py` (dòng 163–185)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_140_InfoStep_is_valid.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.request.POST``, ``super().is_valid()``, ``self._resources_enabled``, ``self.resource_formset.is_valid()``, ``self.set_formset_files(formset)``, ``self._resources_required` & `_formset_has_resources``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.request.POST``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `super().is_valid()` | P1: `True`; P2: `False` | — | kiểu `bool` – không có biên |
| `self._resources_enabled` | P1: `False` → trả về `form_valid` ngay; P2: `True` → kiểm tra formset tài nguyên | — | kiểu `bool` – không có biên |
| `self.resource_formset.is_valid()` | P1: `True`; P2: `False` | — | kiểu `bool` – không có biên |
| `self.request.POST` | P1: không có khóa `"resource-"`; P2: có khóa `"resource-"` lẫn khóa khác → chỉ lưu khóa `"resource-"` | — | số khóa trong `POST`: 0 (biên dưới), 1, 2 |
| `self.set_formset_files(formset)` | P1: chạy bình thường; P2: ném `ValidationError` → `formset_valid = False` | — | không có biên số |
| `self._resources_required` & `_formset_has_resources` | P1: `required=False`; P2: `required=True, has=True`; P3: `required=True, has=False` → thêm lỗi `"Please add at least one resource."` | — | kiểu `bool` – không có biên |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-140-BB-01 | `_resources_enabled`: P1 (`False`), `super().is_valid()`: P1 (`True`) | `super().is_valid()=True`, `_resources_enabled=False` | `step.is_valid()` | Trả về `True`; không ghi `cfp_session["data"]["info__resources"]` | Đúng như kết quả mong đợi | Pass |
| V2-140-BB-02 | `_resources_enabled`: P1 (`False`), `super().is_valid()`: P2 (`False`) | `super().is_valid()=False`, `_resources_enabled=False` | `step.is_valid()` | Trả về `False` | Đúng như kết quả mong đợi | Pass |
| V2-140-BB-03 | `_resources_enabled`: P2, `formset.is_valid()`: P1, `POST`: P2, `set_formset_files`: P1, `required/has`: P2 | `form_valid=True`, `formset_valid=True`, `POST={"resource-0-link": "https://a", "title": "x"}`, `required=True`, `has_resources=True` | `step.is_valid()` | Trả về `True`; `info__resources == {"resource-0-link": "https://a"}`; `non_form_errors` rỗng | Đúng như kết quả mong đợi | Pass |
| V2-140-BB-04 | `set_formset_files`: P2 (`ValidationError`) | `form_valid=True`, `formset_valid=True`, `set_formset_files` ném `ValidationError("bad")`, `required=True`, `has_resources=False` | `step.is_valid()` | Trả về `False`; không thêm lỗi `"Please add at least one resource."` (vì `formset_valid` đã là `False`) | Đúng như kết quả mong đợi | Pass |
| V2-140-BB-05 | `required/has`: P3 (`required=True, has=False`) | `form_valid=True`, `formset_valid=True`, `required=True`, `has_resources=False` | `step.is_valid()` | Trả về `False`; `non_form_errors` chứa `"Please add at least one resource."` | Đúng như kết quả mong đợi | Pass |
| V2-140-BB-06 | `super().is_valid()`: P2 (`False`), `formset`: P1, `required`: P1 (`False`) | `form_valid=False`, `formset_valid=True`, `required=False` | `step.is_valid()` | Trả về `False` (`False and True`) | Đúng như kết quả mong đợi | Pass |
