# V2-110 (ConfirmDialogMixin.dispatch) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.http import HttpResponse
from pretalx.common.views import mixins


pytestmark = pytest.mark.unit


def _make_view(response, use_dialog, apply_result):
    class _Base:
        def dispatch(self, request, *args, **kwargs):
            return response

    class _View(mixins.ConfirmDialogMixin, _Base):
        def _apply_dialog_templates(self, resp):
            return apply_result

    v = _View()
    v.use_confirm_dialog = use_dialog
    return v


def test_c2_use_confirm_dialog_false():
    # Phủ L386→L387 (Đúng)
    resp = HttpResponse(status=200)
    view = _make_view(resp, use_dialog=False, apply_result=True)
    assert view.dispatch(SimpleNamespace()) is resp
    assert "Pretalx-Dialog" not in resp


def test_c2_redirect_branch_true(monkeypatch):
    # Phủ L386→L388 (Sai), L388→L389 (Đúng)
    resp = HttpResponse(status=302, headers={"Location": "/target"})
    sentinel = SimpleNamespace(url="/target")
    monkeypatch.setattr(mixins, "htmx_redirect", lambda u: sentinel)
    view = _make_view(resp, use_dialog=True, apply_result=False)
    assert view.dispatch(SimpleNamespace()) is sentinel


def test_c2_apply_dialog_true():
    # Phủ L386→L388 (Sai), L388→L390 (Sai), L390→L392 (Đúng)
    resp = HttpResponse(status=200)
    view = _make_view(resp, use_dialog=True, apply_result=True)
    assert view.dispatch(SimpleNamespace()) is resp
    assert resp["Pretalx-Dialog"] == "1"


def test_c2_apply_dialog_false():
    # Phủ L386→L388 (Sai), L388→L390 (Sai), L390→L393 (Sai)
    resp = HttpResponse(status=200)
    view = _make_view(resp, use_dialog=True, apply_result=False)
    assert view.dispatch(SimpleNamespace()) is resp
    assert "Pretalx-Dialog" not in resp
