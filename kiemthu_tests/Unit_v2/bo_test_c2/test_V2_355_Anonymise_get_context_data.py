# V2-355 (Anonymise.get_context_data) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.orga.views import submission as submission_views
from pretalx.orga.views.submission import Anonymise


pytestmark = pytest.mark.unit


def test_V2_355_c2_with_next_unanonymised(monkeypatch):
    """Phủ nhánh L902->L903 (Đúng): self.next_unanonymised truthy."""
    base_cls = Anonymise.__bases__[0]
    monkeypatch.setattr(base_cls, "get_context_data", lambda self, **kw: {"base": True, **kw}, raising=False)
    monkeypatch.setattr(submission_views, "Button", lambda **kw: SimpleNamespace(**kw))

    view = object.__new__(Anonymise)
    view.__dict__["next_unanonymised"] = SimpleNamespace(pk=1)
    ctx = view.get_context_data(k=1)

    assert ctx["base"] is True
    assert ctx["k"] == 1
    assert len(ctx["submit_buttons"]) == 2
    assert ctx["submit_buttons"][0].value == "save"
    assert ctx["submit_buttons"][1].value == "next"
    assert ctx["submit_buttons"][1].color == "secondary"


def test_V2_355_c2_without_next_unanonymised(monkeypatch):
    """Phủ nhánh L902->L911 (Sai): self.next_unanonymised falsy."""
    base_cls = Anonymise.__bases__[0]
    monkeypatch.setattr(base_cls, "get_context_data", lambda self, **kw: {}, raising=False)
    monkeypatch.setattr(submission_views, "Button", lambda **kw: SimpleNamespace(**kw))

    view = object.__new__(Anonymise)
    view.__dict__["next_unanonymised"] = None
    ctx = view.get_context_data()

    assert len(ctx["submit_buttons"]) == 1
    assert ctx["submit_buttons"][0].value == "save"
