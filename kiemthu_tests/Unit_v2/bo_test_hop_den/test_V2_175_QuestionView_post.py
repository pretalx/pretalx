"""V2-175 (QuestionView.post) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): request.POST.get("order")
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from django.http import Http404, HttpResponse, HttpResponseBadRequest
from pretalx.orga.views import cfp
from pretalx.orga.views.cfp import QuestionView

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _make_option(pk):
    opt = SimpleNamespace(pk=str(pk), position=None, save=MagicMock())
    return opt

def _make_view(options_map):
    get_resp = HttpResponse("ok")
    view = SimpleNamespace(
        object=SimpleNamespace(options=options_map),
        get=MagicMock(return_value=get_resp),
    )
    return view, get_resp

def _stub_get_object_or_404(monkeypatch):
    def fake_get_object_or_404(qs, pk):
        if str(pk) not in qs:
            raise Http404(f"Option {pk} not found")
        return qs[str(pk)]

    monkeypatch.setattr(cfp, "get_object_or_404", fake_get_object_or_404)

def test_V2_175_BB_01_valid_order_updates_positions_and_calls_get(monkeypatch):
    _stub_get_object_or_404(monkeypatch)
    opt10, opt20 = _make_option(10), _make_option(20)
    view, expected_resp = _make_view({"10": opt10, "20": opt20})
    request = SimpleNamespace(POST={"order": "20,10"})

    resp = QuestionView.post(view, request, "arg1", kw="val")

    assert resp is expected_resp
    assert opt20.position == 0
    assert opt10.position == 1
    opt20.save.assert_called_once_with(update_fields=["position"])
    opt10.save.assert_called_once_with(update_fields=["position"])
    view.get.assert_called_once_with(request, "arg1", kw="val")

def test_V2_175_BB_02_missing_order_returns_bad_request(monkeypatch):
    _stub_get_object_or_404(monkeypatch)
    opt10 = _make_option(10)
    view, _ = _make_view({"10": opt10})
    request = SimpleNamespace(POST={})

    resp = QuestionView.post(view, request)

    assert isinstance(resp, HttpResponseBadRequest)
    assert resp.status_code == 400
    assert resp.content == b"Missing order parameter"
    view.get.assert_not_called()

def test_V2_175_BB_03_empty_order_returns_bad_request(monkeypatch):
    _stub_get_object_or_404(monkeypatch)
    opt10 = _make_option(10)
    view, _ = _make_view({"10": opt10})
    request = SimpleNamespace(POST={"order": ""})

    resp = QuestionView.post(view, request)

    assert isinstance(resp, HttpResponseBadRequest)
    assert resp.status_code == 400
    assert resp.content == b"Missing order parameter"
    view.get.assert_not_called()

def test_V2_175_BB_04_unknown_pk_raises_http404(monkeypatch):
    _stub_get_object_or_404(monkeypatch)
    opt10 = _make_option(10)
    view, _ = _make_view({"10": opt10})
    request = SimpleNamespace(POST={"order": "10,999"})

    with pytest.raises(Http404):
        QuestionView.post(view, request)

    assert opt10.position == 0
    view.get.assert_not_called()

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _setup(monkeypatch, pks):
    options = {str(pk): SimpleNamespace(pk=str(pk), position=None, save=MagicMock()) for pk in pks}

    def fake_get_object_or_404(qs, pk):
        if str(pk) not in qs:
            raise Http404
        return qs[str(pk)]

    monkeypatch.setattr(cfp, "get_object_or_404", fake_get_object_or_404)
    resp_ok = HttpResponse("ok")
    view = SimpleNamespace(object=SimpleNamespace(options=options), get=MagicMock(return_value=resp_ok))
    return view, options, resp_ok

def test_V2_175_BB_05_boundary_zero_items(monkeypatch):
    view, options, _ = _setup(monkeypatch, [1, 2])
    request = SimpleNamespace(POST={"order": ""})

    resp = QuestionView.post(view, request)

    assert isinstance(resp, HttpResponseBadRequest)
    assert resp.status_code == 400
    options["1"].save.assert_not_called()
    options["2"].save.assert_not_called()
    view.get.assert_not_called()

def test_V2_175_BB_06_near_boundary_one_item(monkeypatch):
    view, options, resp_ok = _setup(monkeypatch, [1])
    request = SimpleNamespace(POST={"order": "1"})

    resp = QuestionView.post(view, request)

    assert resp is resp_ok
    assert options["1"].position == 0
    options["1"].save.assert_called_once_with(update_fields=["position"])
    view.get.assert_called_once_with(request)

def test_V2_175_BB_07_near_boundary_two_items(monkeypatch):
    view, options, resp_ok = _setup(monkeypatch, [1, 2])
    request = SimpleNamespace(POST={"order": "2,1"})

    resp = QuestionView.post(view, request)

    assert resp is resp_ok
    assert options["2"].position == 0
    assert options["1"].position == 1
    options["2"].save.assert_called_once_with(update_fields=["position"])
    options["1"].save.assert_called_once_with(update_fields=["position"])
    view.get.assert_called_once_with(request)
