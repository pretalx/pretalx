from types import SimpleNamespace

from pretalx.orga.views import mails as mails_views
from pretalx.orga.views.mails import ComposeMailBaseView


def _make_view(monkeypatch, get_params, base_fields):
    monkeypatch.setattr(
        ComposeMailBaseView.__bases__[0],
        "get_form_kwargs",
        lambda self: {},
        raising=False,
    )
    monkeypatch.setattr(mails_views, "get_send_mail_exceptions", lambda req: [])
    view = ComposeMailBaseView.__new__(ComposeMailBaseView)
    view.request = SimpleNamespace(event="EV", GET=dict(get_params))
    view.form_class = SimpleNamespace(base_fields=dict(base_fields))
    return view


def test_V2_087_BB_05_boundary_zero_base_fields(monkeypatch):
    view = _make_view(monkeypatch, get_params={"subject": "Hi"}, base_fields={})
    assert view.get_form_kwargs()["initial"] == {}


def test_V2_087_BB_06_near_boundary_one_base_field(monkeypatch):
    view = _make_view(
        monkeypatch, get_params={"subject": "Hi"}, base_fields={"subject": None}
    )
    assert view.get_form_kwargs()["initial"] == {"subject": "Hi"}


def test_V2_087_BB_07_near_boundary_two_base_fields_partial_match(monkeypatch):
    view = _make_view(
        monkeypatch,
        get_params={"subject": "Hi"},
        base_fields={"subject": None, "text": None},
    )
    assert view.get_form_kwargs()["initial"] == {"subject": "Hi"}
