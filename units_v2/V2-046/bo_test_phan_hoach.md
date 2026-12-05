# V2-046 · `InfoStep.get_resource_formset` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/flow/steps.py` (dòng 106–132)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_046_InfoStep_get_resource_formset.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self._get_stored_resource_files()``, ``self.cfp_session["data"]["info__resources"]``, ``self._resources_enabled``, ``submission``, ``from_storage``, ``self.request.method``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self._get_stored_resource_files()``, ``self.cfp_session["data"]["info__resources"]``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self._resources_enabled` | P1: `False` → trả về `None`; P2: `True` → tạo formset | — | không có biên (`bool`) |
| `submission` | P1: đối tượng có `resources.all()`; P2: `None` → dùng `Resource.objects.none()` | — | không có biên |
| `from_storage` | P1: `False`; P2: `True` | — | không có biên (`bool`) |
| `self.request.method` | P1: `"POST"`; P2: khác `"POST"` (vd `"GET"`) | — | không có biên |
| `self._get_stored_resource_files()` | P1: rỗng `{}`; P2: có key mới (chưa có trong `FILES`); P3: có key trùng `FILES` (giữ file mới upload) | — | số lượng file lưu tạm: 0, 1, 2 |
| `self.cfp_session["data"]["info__resources"]` | P1: không rỗng; P2: rỗng / không tồn tại | — | số phần tử `stored`: 0 vs 1 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-046-BB-01 | `_resources_enabled`: P1 | `_resources_enabled=False` | `submission=None, from_storage=False` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-046-BB-02 | `_resources_enabled`: P2; `submission`: P1; `from_storage`: P1; `method`: P1; `stored_files`: P2 | POST có `FILES={"f1": new1}`, stored files `{"f2": old2}` | `submission=sub, from_storage=False` | Formset với `data=POST`, `files={"f1": new1, "f2": old2}`, `queryset=sub.resources.all()`, `prefix="resource"` | Đúng như kết quả mong đợi | Pass |
| V2-046-BB-03 | `method`: P1; `from_storage`: P1; `stored_files`: P3 | POST có `FILES={"f1": new1}`, stored files `{"f1": old1}` | `submission=None, from_storage=False` | Formset giữ `files["f1"] == new1` (không bị ghi đè bởi `old1`), `queryset=Resource.objects.none()` | Đúng như kết quả mong đợi | Pass |
| V2-046-BB-04 | `method`: P1; `from_storage`: P2; `stored`: P1 | POST nhưng `from_storage=True`, `cfp_session` có `info__resources={"k": "v"}` | `submission=sub, from_storage=True` | Formset khởi tạo từ `QueryDict` chứa `{"k": "v"}`, `files=self.get_files()`, `prefix="resource"` | Đúng như kết quả mong đợi | Pass |
| V2-046-BB-05 | `method`: P2; `stored`: P2 | GET, `cfp_session={}` | `submission=None, from_storage=False` | Formset khởi tạo không có `data`/`files`, chỉ có `queryset` và `prefix="resource"` | Đúng như kết quả mong đợi | Pass |
