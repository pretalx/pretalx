# V2-060 (FormSignalMixin.extra_forms) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.views import generic as generic_module
from pretalx.common.views.generic import FormSignalMixin

pytestmark = pytest.mark.unit


def _make_view(signal_path):
    class _DummyView(FormSignalMixin):
        extra_forms_signal = signal_path

        def get_form_kwargs(self):
            return {"k": 1}

    v = _DummyView()
    v.request = SimpleNamespace(event="ev")
    return v


def test_c2_no_signal_early_return():
    # L77->L78 (True)
    assert _make_view("").extra_forms == []


def test_c2_signal_zero_responses(monkeypatch):
    # L77->L79 (False), L83->L92 (0 iter)
    monkeypatch.setattr(
        generic_module,
        "import_string",
        lambda p: SimpleNamespace(send_robust=lambda **kw: []),
    )
    assert _make_view("sig").extra_forms == []


def test_c2_all_response_branches(monkeypatch):
    # L83->L86 (loop), L86->L87 (Exception), L86->L88 (not Exception),
    # L88->L89 (list), L88->L90 (not list), L90->L83 (falsy), L90->L91 (truthy), L83->L92 (exit)
    responses = [
        (object(), ValueError("err")),
        (object(), ["f1", "f2"]),
        (object(), None),
        (object(), "f3"),
    ]
    monkeypatch.setattr(
        generic_module,
        "import_string",
        lambda p: SimpleNamespace(send_robust=lambda **kw: list(responses)),
    )
    assert _make_view("sig").extra_forms == ["f1", "f2", "f3"]
