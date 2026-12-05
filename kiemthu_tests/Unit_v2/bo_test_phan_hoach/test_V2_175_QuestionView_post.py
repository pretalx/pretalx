"""V2-175 (QuestionView.post) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `request.POST.get("order")` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.http import Http404, HttpResponse, HttpResponseBadRequest

from pretalx.orga.views import cfp
from pretalx.orga.views.cfp import QuestionView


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
