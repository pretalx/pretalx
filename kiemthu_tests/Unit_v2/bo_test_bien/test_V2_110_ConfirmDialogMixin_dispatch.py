"""V2-110 (ConfirmDialogMixin.dispatch) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `response.status_code` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-110 (ConfirmDialogMixin.dispatch) — Bộ test Hộp đen: Giá trị biên & Cận biên
from types import SimpleNamespace
import pytest
from django.http import HttpResponse
from pretalx.common.views import mixins


pytestmark = pytest.mark.unit


def _run_with_status(monkeypatch, status_code):
    resp = HttpResponse(status=status_code, headers={"Location": "/next"})
    redirect_marker = SimpleNamespace(redirected=True)
    calls = []
    monkeypatch.setattr(
        mixins, "htmx_redirect", lambda url: calls.append(url) or redirect_marker
    )

    class _Base:
        def dispatch(self, request, *args, **kwargs):
            return resp

    class _View(mixins.ConfirmDialogMixin, _Base):
        def _apply_dialog_templates(self, r):
            return False

    view = _View()
    view.use_confirm_dialog = True
    result = view.dispatch(SimpleNamespace())
    return result, resp, redirect_marker, calls


def test_V2_110_BVA_01_status_299_not_redirected(monkeypatch):
    result, resp, _, calls = _run_with_status(monkeypatch, 299)
    assert result is resp
    assert calls == []


def test_V2_110_BVA_02_status_300_redirected(monkeypatch):
    result, _, marker, calls = _run_with_status(monkeypatch, 300)
    assert result is marker
    assert calls == ["/next"]


def test_V2_110_BVA_03_status_301_redirected(monkeypatch):
    result, _, marker, calls = _run_with_status(monkeypatch, 301)
    assert result is marker
    assert calls == ["/next"]


def test_V2_110_BVA_04_status_399_redirected(monkeypatch):
    result, _, marker, calls = _run_with_status(monkeypatch, 399)
    assert result is marker
    assert calls == ["/next"]


def test_V2_110_BVA_05_status_400_not_redirected(monkeypatch):
    result, resp, _, calls = _run_with_status(monkeypatch, 400)
    assert result is resp
    assert calls == []
