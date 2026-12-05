"""V2-175 (QuestionView.post) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `request.POST.get("order")` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from django.http import Http404, HttpResponse, HttpResponseBadRequest

from pretalx.orga.views import cfp
from pretalx.orga.views.cfp import QuestionView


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
