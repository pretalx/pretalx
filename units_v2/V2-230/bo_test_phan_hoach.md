# V2-230 · `SubmissionsEditView.formset` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 439–460)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_230_SubmissionsEditView_formset.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self._resources_enabled` | P1: `False` (→ `None`); P2: `True` (→ tạo formset) | không có | không có biên số (kiểu bool) |
| `self.request.method` | P1: `"POST"` (truyền `request.POST`, `request.FILES`); P2: khác `"POST"` (VD `"GET"`, truyền `None`, `files=None`) | không có | không có biên số – chỉ phân hoạch |
| `self.object` | P1: đối tượng submission khác `None` (dùng `submission.resources.select_related("submission__event")`); P2: `None` (dùng `Resource.objects.none()`) | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-230-BB-01 | _resources_enabled: P1 | stub `inlineformset_factory`; `self._resources_enabled = False` | `view.formset` | Trả về `None`, không gọi `inlineformset_factory` | Đúng như kết quả mong đợi | Pass |
| V2-230-BB-02 | _resources_enabled: P2; method: P1; object: P1 | stub `inlineformset_factory`, `self.object` có `.resources.select_related(...)`, `request.method="POST"` | `view.formset` | Gọi `formset_class(request.POST, files=request.FILES, queryset=qs, prefix="resource")` và trả về instance | Đúng như kết quả mong đợi | Pass |
| V2-230-BB-03 | _resources_enabled: P2; method: P2; object: P2 | stub `inlineformset_factory`, `Resource.objects.none()`, `self.object=None`, `request.method="GET"` | `view.formset` | Gọi `formset_class(None, files=None, queryset=empty_qs, prefix="resource")` và trả về instance | Đúng như kết quả mong đợi | Pass |
