# Biến đầu vào được kiểm thử: `kwargs["event"]`, `*args, **kwargs` (khác `"event"`)
# Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm)
"""V2-291 · BaseEventExtraLinkFormSet.__init__ — Bộ test Phân hoạch (Black-box)."""

from types import SimpleNamespace

from i18nfield.forms import I18nFormSetMixin

from pretalx.event.interfaces.forms.event import BaseEventExtraLinkFormSet


def _stub_super_init(monkeypatch):
    captured = {}

    def fake_init(self, *args, **kwargs):
        captured["args"] = args
        captured["kwargs"] = kwargs

    monkeypatch.setattr(I18nFormSetMixin, "__init__", fake_init)
    return captured


def test_V2_291_BB_01_init_with_event(monkeypatch):
    """V2-291-BB-01: có event -> gán self.event và đặt kwargs['locales'] = event.locales."""
    captured = _stub_super_init(monkeypatch)
    event = SimpleNamespace(locales=["en", "vi"])
    formset = BaseEventExtraLinkFormSet.__new__(BaseEventExtraLinkFormSet)

    BaseEventExtraLinkFormSet.__init__(formset, event=event, prefix="links")

    assert formset.event is event
    assert captured["args"] == ()
    assert captured["kwargs"] == {"locales": ["en", "vi"], "prefix": "links"}


def test_V2_291_BB_02_init_without_event(monkeypatch):
    """V2-291-BB-02: không truyền event -> self.event is None, không gán locales."""
    captured = _stub_super_init(monkeypatch)
    formset = BaseEventExtraLinkFormSet.__new__(BaseEventExtraLinkFormSet)

    BaseEventExtraLinkFormSet.__init__(formset, prefix="links")

    assert formset.event is None
    assert captured["kwargs"] == {"prefix": "links"}


def test_V2_291_BB_03_init_with_event_none_preserves_locales(monkeypatch):
    """V2-291-BB-03: event=None -> không ghi đè locales đã truyền sẵn."""
    captured = _stub_super_init(monkeypatch)
    formset = BaseEventExtraLinkFormSet.__new__(BaseEventExtraLinkFormSet)

    BaseEventExtraLinkFormSet.__init__(formset, event=None, locales=["de"])

    assert formset.event is None
    assert captured["kwargs"] == {"locales": ["de"]}
