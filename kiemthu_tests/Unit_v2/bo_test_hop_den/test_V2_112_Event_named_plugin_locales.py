"""V2-112 (Event.named_plugin_locales) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): danh sách receiver của register_locales, danh sách ngôn ngữ của một receiver (locales)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): phần tử ngôn ngữ trong locales, self.named_locales
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.event.models import event as event_model

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _run(monkeypatch, responses, named_locales=()):
    ev = SimpleNamespace(named_locales=named_locales)
    monkeypatch.setattr(
        event_model.register_locales,
        "send",
        lambda sender: responses if sender is ev else [],
    )
    return event_model.Event.named_plugin_locales.func(ev)

def test_V2_112_BB_01_no_receivers(monkeypatch):
    assert _run(monkeypatch, []) == {}

def test_V2_112_BB_02_receiver_with_empty_locales(monkeypatch):
    assert _run(monkeypatch, [(object(), [])]) == {}

def test_V2_112_BB_03_tuple_locale(monkeypatch):
    assert _run(monkeypatch, [(object(), [("tlh", "Klingon")])]) == {"tlh": "Klingon"}

def test_V2_112_BB_04_string_locale_from_language_names(monkeypatch):
    result = _run(monkeypatch, [(object(), ["en"])])
    assert result == {"en": event_model.LANGUAGE_NAMES["en"]}

def test_V2_112_BB_05_string_locale_overridden_by_named_locales(monkeypatch):
    original_en = event_model.LANGUAGE_NAMES["en"]
    result = _run(
        monkeypatch,
        [(object(), ["en"])],
        named_locales=[("en", "Custom English")],
    )
    assert result == {"en": "Custom English"}
    assert event_model.LANGUAGE_NAMES["en"] == original_en

def test_V2_112_BB_06_unknown_string_locale_falls_back_to_code(monkeypatch):
    assert _run(monkeypatch, [(object(), ["xx-unknown"])]) == {
        "xx-unknown": "xx-unknown"
    }

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _run_bva(monkeypatch, responses):
    ev = SimpleNamespace(named_locales=[])
    monkeypatch.setattr(event_model.register_locales, "send", lambda sender: responses)
    return event_model.Event.named_plugin_locales.func(ev)

def test_V2_112_BVA_01_zero_receivers(monkeypatch):
    assert _run_bva(monkeypatch, []) == {}

def test_V2_112_BVA_02_one_receiver_zero_locales(monkeypatch):
    assert _run_bva(monkeypatch, [(object(), [])]) == {}

def test_V2_112_BVA_03_one_receiver_one_locale(monkeypatch):
    assert _run_bva(monkeypatch, [(object(), [("tlh", "Klingon")])]) == {"tlh": "Klingon"}

def test_V2_112_BVA_04_two_receivers_two_locales_each(monkeypatch):
    result = _run_bva(
        monkeypatch,
        [
            (object(), [("a", "A"), "zz"]),
            (object(), [("b", "B"), "yy"]),
        ],
    )
    assert result == {"a": "A", "zz": "zz", "b": "B", "yy": "yy"}

def test_V2_112_BVA_05_one_receiver_two_locales(monkeypatch):
    result = _run_bva(monkeypatch, [(object(), [("a", "A"), "zz"])])
    assert result == {"a": "A", "zz": "zz"}
