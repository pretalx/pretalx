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


def test_V2_175_C2_01_missing_order_true_branch(monkeypatch):
    """Phủ nhánh L466→L467 (True): order rỗng/None trả về 400."""
    view, _, _ = _setup(monkeypatch, [1])
    request = SimpleNamespace(POST={})

    resp = QuestionView.post(view, request)

    assert isinstance(resp, HttpResponseBadRequest)
    assert resp.content == b"Missing order parameter"
    view.get.assert_not_called()


def test_V2_175_C2_02_single_item_loop_enter_and_exit(monkeypatch):
    """Phủ nhánh L466→L468 (False), L469→L470 (lặp 1 lần), L469→L473 (thoát vòng lặp)."""
    view, options, resp_ok = _setup(monkeypatch, [10])
    request = SimpleNamespace(POST={"order": "10"})

    resp = QuestionView.post(view, request)

    assert resp is resp_ok
    assert options["10"].position == 0
    options["10"].save.assert_called_once_with(update_fields=["position"])
    view.get.assert_called_once_with(request)


def test_V2_175_C2_03_two_items_loop_multiple_iterations(monkeypatch):
    """Phủ vòng lặp 2 lần (L469→L470→L469→L470→L473)."""
    view, options, resp_ok = _setup(monkeypatch, [10, 20])
    request = SimpleNamespace(POST={"order": "20,10"})

    resp = QuestionView.post(view, request)

    assert resp is resp_ok
    assert options["20"].position == 0
    assert options["10"].position == 1
    options["20"].save.assert_called_once_with(update_fields=["position"])
    options["10"].save.assert_called_once_with(update_fields=["position"])
    view.get.assert_called_once_with(request)
