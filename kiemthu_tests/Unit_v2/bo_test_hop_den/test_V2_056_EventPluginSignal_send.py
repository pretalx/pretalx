"""V2-056 (EventPluginSignal.send) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): _is_active từng receiver
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): sender, self.receivers / cache, app_cache
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace as NS
import pytest
from pretalx.common import signals
from pretalx.common.signals import EventPluginSignal
from pretalx.event.models import Event

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _recv(module, name="recv", result=None, calls=None):
    def func(**kwargs):
        if calls is not None:
            calls.append(kwargs)
        return result

    func.__module__ = module
    func.__name__ = name
    return func

@pytest.fixture
def pages_cache(monkeypatch):
    monkeypatch.setitem(signals.app_cache, "pretalx_pages", NS(name="pretalx_pages"))

def _event(plugins=""):
    return Event(pk=999, slug="ev", plugins=plugins)

def test_V2_056_BB_01(monkeypatch, mocker):
    monkeypatch.setattr(signals, "app_cache", {})
    populate = mocker.patch.object(signals, "_populate_app_cache")
    calls = []
    sig = EventPluginSignal()
    sig.connect(_recv("pretalx_pages.signals.r2", "r2", calls=calls), weak=False)
    assert sig.send(sender=None) == []
    populate.assert_called_once()
    assert calls == []

def test_V2_056_BB_02():
    sig = EventPluginSignal()
    sig.connect(_recv("pretalx.common.x"), weak=False)
    with pytest.raises(ValueError, match="Sender needs to be an event."):
        sig.send(sender="abc")

def test_V2_056_BB_03():
    assert EventPluginSignal().send(sender=_event()) == []

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_056_BB_04(pages_cache):
    calls = []
    sig = EventPluginSignal()
    sig.connect(_recv("pretalx_pages.signals", calls=calls), weak=False)
    assert sig.send(sender=_event("")) == []
    assert calls == []

def test_V2_056_BB_05(pages_cache):
    calls = []
    r1 = _recv("pretalx.common", "r1", result="a", calls=calls)
    sig = EventPluginSignal()
    sig.connect(r1, weak=False)
    ev = _event()
    assert sig.send(sender=ev, foo=1) == [(r1, "a")]
    assert calls == [{"signal": sig, "sender": ev, "foo": 1}]

def test_V2_056_BB_06(pages_cache):
    # module "core" dùng tiền tố pretalx.common.* để thuộc CORE_MODULES
    rz, ra = _recv("pretalx.common.z"), _recv("pretalx.common.a")
    sig = EventPluginSignal()
    sig.connect(rz, weak=False)
    sig.connect(ra, weak=False)
    result = sig.send(sender=_event())
    assert [r[0] for r in result] == [ra, rz]
