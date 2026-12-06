# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-230` (`SubmissionsEditView.formset`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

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

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_230_SubmissionsEditView_formset.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_230_SubmissionsEditView_formset.py
"""V2-230 (SubmissionsEditView.formset) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self._resources_enabled, self.request.method, self.object
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from pretalx.cfp.views import user as user_views

from pretalx.cfp.views.user import SubmissionsEditView

def test_V2_230_BB_01(monkeypatch):
    factory_mock = MagicMock()
    monkeypatch.setattr(user_views, "inlineformset_factory", factory_mock)

    view = SubmissionsEditView.__new__(SubmissionsEditView)
    view.__dict__["_resources_enabled"] = False
    view.object = None
    view.request = SimpleNamespace(method="GET", POST={}, FILES={})

    assert view.formset is None
    factory_mock.assert_not_called()

def test_V2_230_BB_02(monkeypatch):
    instance_out = object()
    formset_cls = MagicMock(return_value=instance_out)
    factory_mock = MagicMock(return_value=formset_cls)
    monkeypatch.setattr(user_views, "inlineformset_factory", factory_mock)

    sub_qs = object()
    select_mock = MagicMock(return_value=sub_qs)
    post_data, files_data = {"k": "v"}, {"f": "bin"}

    view = SubmissionsEditView.__new__(SubmissionsEditView)
    view.__dict__["_resources_enabled"] = True
    view.object = SimpleNamespace(resources=SimpleNamespace(select_related=select_mock))
    view.request = SimpleNamespace(method="POST", POST=post_data, FILES=files_data)

    res = view.formset

    assert res is instance_out
    select_mock.assert_called_once_with("submission__event")
    formset_cls.assert_called_once_with(
        post_data, files=files_data, queryset=sub_qs, prefix="resource"
    )

def test_V2_230_BB_03(monkeypatch):
    instance_out = object()
    formset_cls = MagicMock(return_value=instance_out)
    factory_mock = MagicMock(return_value=formset_cls)
    empty_qs = object()
    monkeypatch.setattr(user_views, "inlineformset_factory", factory_mock)
    monkeypatch.setattr(
        user_views,
        "Resource",
        SimpleNamespace(objects=SimpleNamespace(none=lambda: empty_qs)),
    )

    view = SubmissionsEditView.__new__(SubmissionsEditView)
    view.__dict__["_resources_enabled"] = True
    view.object = None
    view.request = SimpleNamespace(method="GET", POST={"a": "1"}, FILES={"f": "1"})

    res = view.formset

    assert res is instance_out
    formset_cls.assert_called_once_with(
        None, files=None, queryset=empty_qs, prefix="resource"
    )
```
