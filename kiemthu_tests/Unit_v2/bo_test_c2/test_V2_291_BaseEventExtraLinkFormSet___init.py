"""V2-291 · BaseEventExtraLinkFormSet.__init__ — Bộ test Hộp trắng C2 (100% nhánh)."""

from types import SimpleNamespace

from i18nfield.forms import I18nFormSetMixin

from pretalx.event.interfaces.forms.event import BaseEventExtraLinkFormSet


def test_V2_291_C2_branch_L416_true_event_truthy(monkeypatch):
    """Nhánh C2 #1: L416→L417 (Đúng: self.event truthy -> gán kwargs['locales'])."""
    captured = {}
    monkeypatch.setattr(
        I18nFormSetMixin,
        "__init__",
        lambda self, *args, **kwargs: captured.update({"args": args, "kwargs": kwargs}),
    )
    event = SimpleNamespace(locales=["en"])
    obj = BaseEventExtraLinkFormSet.__new__(BaseEventExtraLinkFormSet)

    BaseEventExtraLinkFormSet.__init__(obj, "arg1", event=event)

    assert obj.event is event
    assert captured["args"] == ("arg1",)
    assert captured["kwargs"] == {"locales": ["en"]}


def test_V2_291_C2_branch_L416_false_event_falsy(monkeypatch):
    """Nhánh C2 #2: L416→L418 (Sai: self.event None -> bỏ qua gán kwargs['locales'])."""
    captured = {}
    monkeypatch.setattr(
        I18nFormSetMixin,
        "__init__",
        lambda self, *args, **kwargs: captured.update({"args": args, "kwargs": kwargs}),
    )
    obj = BaseEventExtraLinkFormSet.__new__(BaseEventExtraLinkFormSet)

    BaseEventExtraLinkFormSet.__init__(obj, "arg1")

    assert obj.event is None
    assert captured["args"] == ("arg1",)
    assert captured["kwargs"] == {}
