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
