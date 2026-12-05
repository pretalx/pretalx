from types import SimpleNamespace

from pretalx.orga.views import mails as mails_views
from pretalx.orga.views.mails import ComposeMailBaseView


def _make_view(monkeypatch, get_params=None, base_fields=None, template=None, errors=()):
    monkeypatch.setattr(
        ComposeMailBaseView.__bases__[0],
        "get_form_kwargs",
        lambda self: {},
        raising=False,
    )

    class FakeManager:
        def filter(self, pk=None):
            return SimpleNamespace(first=lambda: template)

    monkeypatch.setattr(mails_views.MailTemplate, "objects", FakeManager())
    monkeypatch.setattr(mails_views, "get_send_mail_exceptions", lambda req: list(errors))

    view = ComposeMailBaseView.__new__(ComposeMailBaseView)
    view.request = SimpleNamespace(event="EV", GET=dict(get_params or {}))
    view.form_class = SimpleNamespace(base_fields=dict(base_fields or {}))
    return view


def test_V2_087_C2_no_template_empty_base_fields(monkeypatch):
    # Nhánh L465→L474 (Sai), L474→L477 (thoát vòng lặp ngay)
    view = _make_view(monkeypatch, get_params={}, base_fields={}, errors=[])
    kw = view.get_form_kwargs()
    assert kw["initial"] == {}
    assert kw["may_skip_queue"] is True


def test_V2_087_C2_template_found_and_loop_both_branches(monkeypatch):
    # Nhánh L465→L466 (Đúng), L469→L470 (Đúng),
    # L474→L475 (lặp), L475→L476 (Đúng: subject), L475→L474 (Sai: text), L474→L477 (thoát)
    tpl = SimpleNamespace(subject="S", text="T", reply_to="R", bcc="B")
    view = _make_view(
        monkeypatch,
        get_params={"template": "1", "subject": "S2"},
        base_fields={"subject": None, "text": None},
        template=tpl,
        errors=["E"],
    )
    kw = view.get_form_kwargs()
    assert kw["initial"] == {"subject": "S2", "text": "T", "reply_to": "R", "bcc": "B"}
    assert kw["may_skip_queue"] is False


def test_V2_087_C2_template_not_found(monkeypatch):
    # Nhánh L465→L466 (Đúng), L469→L474 (Sai)
    view = _make_view(
        monkeypatch,
        get_params={"template": "404"},
        base_fields={"subject": None},
        template=None,
        errors=[],
    )
    kw = view.get_form_kwargs()
    assert kw["initial"] == {}
    assert kw["may_skip_queue"] is True
