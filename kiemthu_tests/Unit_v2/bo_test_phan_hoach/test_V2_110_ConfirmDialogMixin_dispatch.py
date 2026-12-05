"""V2-110 (ConfirmDialogMixin.dispatch) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `response.status_code`, `self.use_confirm_dialog`, `response.headers.get("Location")`, `self._apply_dialog_templates(response)` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-110 (ConfirmDialogMixin.dispatch) — Bộ test Hộp đen: Phân hoạch
from types import SimpleNamespace
import pytest
from django.http import HttpResponse
from pretalx.common.views import mixins


pytestmark = pytest.mark.unit


def _make_view(response, *, use_dialog=True, apply_result=True):
    class _Base:
        def dispatch(self, request, *args, **kwargs):
            return response

    class _View(mixins.ConfirmDialogMixin, _Base):
        def _apply_dialog_templates(self, resp):
            return apply_result

    view = _View()
    view.use_confirm_dialog = use_dialog
    return view


def test_V2_110_BB_01_dialog_disabled_returns_response_unchanged(monkeypatch):
    resp = HttpResponse(status=302, headers={"Location": "/next"})
    called = []
    monkeypatch.setattr(mixins, "htmx_redirect", lambda url: called.append(url))
    view = _make_view(resp, use_dialog=False, apply_result=True)

    result = view.dispatch(SimpleNamespace())
    assert result is resp
    assert called == []
    assert "Pretalx-Dialog" not in resp


def test_V2_110_BB_02_redirect_with_location_calls_htmx_redirect(monkeypatch):
    resp = HttpResponse(status=302, headers={"Location": "/done"})
    redirected = SimpleNamespace(tag="htmx-redirect")
    seen = []
    monkeypatch.setattr(
        mixins, "htmx_redirect", lambda url: seen.append(url) or redirected
    )
    view = _make_view(resp, use_dialog=True)

    result = view.dispatch(SimpleNamespace())
    assert result is redirected
    assert seen == ["/done"]


def test_V2_110_BB_03_redirect_without_location_applies_dialog(monkeypatch):
    resp = HttpResponse(status=302)
    called = []
    monkeypatch.setattr(mixins, "htmx_redirect", lambda url: called.append(url))
    view = _make_view(resp, use_dialog=True, apply_result=True)

    result = view.dispatch(SimpleNamespace())
    assert result is resp
    assert called == []
    assert resp["Pretalx-Dialog"] == "1"


def test_V2_110_BB_04_ok_response_applies_dialog_header():
    resp = HttpResponse(status=200)
    view = _make_view(resp, use_dialog=True, apply_result=True)

    result = view.dispatch(SimpleNamespace())
    assert result is resp
    assert resp["Pretalx-Dialog"] == "1"


def test_V2_110_BB_05_error_response_without_template_apply():
    resp = HttpResponse(status=400, headers={"Location": "/x"})
    view = _make_view(resp, use_dialog=True, apply_result=False)

    result = view.dispatch(SimpleNamespace())
    assert result is resp
    assert "Pretalx-Dialog" not in resp
