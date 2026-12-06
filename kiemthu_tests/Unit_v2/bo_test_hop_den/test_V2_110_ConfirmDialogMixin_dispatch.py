"""V2-110 (ConfirmDialogMixin.dispatch) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): response.status_code
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.use_confirm_dialog, response.headers.get('Location'), self._apply_dialog_templates(response), response.headers.get("Location")
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from django.http import HttpResponse
from pretalx.common.views import mixins

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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

def test_V2_110_BVA_06_status_398_redirected(monkeypatch):
    result, _, marker, calls = _run_with_status(monkeypatch, 398)
    assert result is marker
    assert calls == ["/next"]
