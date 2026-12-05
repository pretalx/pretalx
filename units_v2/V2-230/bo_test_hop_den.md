# Kiểm thử Hộp đen hợp nhất — V2-230 (`SubmissionsEditView.formset`)

- **File nguồn:** `src/pretalx/cfp/views/user.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_230_SubmissionsEditView_formset.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self._resources_enabled | P1: False (→ None); P2: True (→ tạo formset) | không có |
| Self.request.method | P1: "POST" (truyền request.POST, request.FILES); P2: khác "POST" (VD "GET", truyền None, files=None) | không có |
| Self.object | P1: đối tượng submission khác None (dùng submission.resources.select_related("submission__event")); P2: None (dùng Resource.objects.none()) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-230-BB-01` | Phân hoạch | _resources_enabled: P1 | stub inlineformset_factory; self._resources_enabled = False | view.formset | Trả về None, không gọi inlineformset_factory | Đúng như kết quả mong đợi | **Pass** |
| `V2-230-BB-02` | Phân hoạch | _resources_enabled: P2; method: P1; object: P1 | stub inlineformset_factory, self.object có .resources.select_related(...), request.method="POST" | view.formset | Gọi formset_class(request.POST, files=request.FILES, queryset=qs, prefix="resource") và trả về instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-230-BB-03` | Phân hoạch | _resources_enabled: P2; method: P2; object: P2 | stub inlineformset_factory, Resource.objects.none(), self.object=None, request.method="GET" | view.formset | Gọi formset_class(None, files=None, queryset=empty_qs, prefix="resource") và trả về instance | Đúng như kết quả mong đợi | **Pass** |
