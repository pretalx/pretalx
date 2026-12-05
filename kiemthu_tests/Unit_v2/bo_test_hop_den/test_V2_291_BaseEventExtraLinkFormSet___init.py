"""V2-291 (BaseEventExtraLinkFormSet.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): kwargs['event'], *args, **kwargs (khác 'event')
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
