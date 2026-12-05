# V2-230 (SubmissionsEditView.formset) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest

from pretalx.cfp.views import user as user_views
from pretalx.cfp.views.user import SubmissionsEditView

pytestmark = pytest.mark.unit


def test_submissions_edit_view_formset_disabled_branch(monkeypatch):
    """Phủ nhánh L440->L441 (Đúng: not self._resources_enabled)."""
    factory_mock = MagicMock()
    monkeypatch.setattr(user_views, "inlineformset_factory", factory_mock)

    view = SubmissionsEditView.__new__(SubmissionsEditView)
    view.__dict__["_resources_enabled"] = False
    view.object = None
    view.request = SimpleNamespace(method="GET", POST={}, FILES={})

    assert view.formset is None
    factory_mock.assert_not_called()


def test_submissions_edit_view_formset_enabled_branches(monkeypatch):
    """Phủ nhánh L440->L442 (Sai) kèm cả hai nhánh biểu thức điều kiện POST/GET và submission/None."""
    out1, out2 = object(), object()
    formset_cls = MagicMock(side_effect=[out1, out2])
    monkeypatch.setattr(user_views, "inlineformset_factory", MagicMock(return_value=formset_cls))
    empty_qs = object()
    monkeypatch.setattr(
        user_views,
        "Resource",
        SimpleNamespace(objects=SimpleNamespace(none=lambda: empty_qs)),
    )

    sub_qs = object()
    view_post = SubmissionsEditView.__new__(SubmissionsEditView)
    view_post.__dict__["_resources_enabled"] = True
    view_post.object = SimpleNamespace(
        resources=SimpleNamespace(select_related=lambda path: sub_qs)
    )
    view_post.request = SimpleNamespace(method="POST", POST={"x": "1"}, FILES={"f": "2"})
    assert view_post.formset is out1

    view_get = SubmissionsEditView.__new__(SubmissionsEditView)
    view_get.__dict__["_resources_enabled"] = True
    view_get.object = None
    view_get.request = SimpleNamespace(method="GET", POST={}, FILES={})
    assert view_get.formset is out2
