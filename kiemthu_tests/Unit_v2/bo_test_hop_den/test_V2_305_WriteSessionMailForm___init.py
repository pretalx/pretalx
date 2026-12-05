"""V2-305 (WriteSessionMailForm.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): event.locales
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): filtered_submissions, has_filters
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.mail.interfaces.forms import compose as compose_module
from pretalx.mail.interfaces.forms.compose import (
    WriteMailBaseForm,
    WriteSessionMailForm,
)

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _make_event(locales, submissions=()):
    none_marker = ["NONE_QS"]
    subs_mgr = SimpleNamespace(
        none=lambda: none_marker,
        order_by=lambda field: list(submissions),
    )
    return SimpleNamespace(locales=list(locales), submissions=subs_mgr), none_marker

def _stub_dependencies(monkeypatch, ordered_speakers):
    def fake_super_init(self, *args, event=None, **kwargs):
        self.fields = {
            "submissions": SimpleNamespace(choices=[]),
            "speakers": SimpleNamespace(queryset=None, label_from_instance=None),
            "subject": SimpleNamespace(help_text=""),
        }

    reachable_qs = SimpleNamespace(order_by=lambda expr: ordered_speakers)
    monkeypatch.setattr(WriteMailBaseForm, "__init__", fake_super_init)
    monkeypatch.setattr(compose_module, "submitters_for_event", lambda ev, include_bare=True: ["RAW"])
    monkeypatch.setattr(compose_module, "filter_reachable", lambda qs: reachable_qs)

def test_V2_305_BB_01_single_locale_default_filters(monkeypatch):
    s1 = SimpleNamespace(code="ABC1", title="Alpha")
    s2 = SimpleNamespace(code="DEF2", title="Beta")
    event, none_marker = _make_event(["en"], submissions=[s1, s2])
    ordered_speakers = ["SPK_ORDERED"]
    _stub_dependencies(monkeypatch, ordered_speakers)

    form = WriteSessionMailForm.__new__(WriteSessionMailForm)
    WriteSessionMailForm.__init__(form, event=event)

    assert form.event is event
    assert form.filtered_submissions is none_marker
    assert form.has_filters is False
    assert form.fields["submissions"].choices == [("ABC1", "Alpha"), ("DEF2", "Beta")]
    assert form.fields["speakers"].queryset is ordered_speakers
    assert form.fields["speakers"].label_from_instance(
        SimpleNamespace(get_display_name=lambda: "Alice")
    ) == "Alice"
    assert form.fields["subject"].help_text == ""
    assert form.warnings == []

def test_V2_305_BB_02_multi_locale_custom_filtered_submissions(monkeypatch):
    event, _ = _make_event(["en", "de"], submissions=[])
    ordered_speakers = ["SPK_ORDERED"]
    _stub_dependencies(monkeypatch, ordered_speakers)
    custom_qs = ["CUSTOM_SUBS"]

    form = WriteSessionMailForm.__new__(WriteSessionMailForm)
    WriteSessionMailForm.__init__(
        form, event=event, filtered_submissions=custom_qs, has_filters=True
    )

    assert form.filtered_submissions is custom_qs
    assert form.has_filters is True
    assert "multiple languages" in str(form.fields["subject"].help_text)
    assert form.warnings == []

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _init_with_locales(monkeypatch, locales):
    event = SimpleNamespace(
        locales=list(locales),
        submissions=SimpleNamespace(none=lambda: [], order_by=lambda field: []),
    )

    def fake_super_init(self, *args, event=None, **kwargs):
        self.fields = {
            "submissions": SimpleNamespace(choices=[]),
            "speakers": SimpleNamespace(queryset=None, label_from_instance=None),
            "subject": SimpleNamespace(help_text=""),
        }

    monkeypatch.setattr(WriteMailBaseForm, "__init__", fake_super_init)
    monkeypatch.setattr(compose_module, "submitters_for_event", lambda ev, include_bare=True: [])
    monkeypatch.setattr(
        compose_module,
        "filter_reachable",
        lambda qs: SimpleNamespace(order_by=lambda expr: []),
    )

    form = WriteSessionMailForm.__new__(WriteSessionMailForm)
    WriteSessionMailForm.__init__(form, event=event)
    return form

def test_V2_305_BB_03_near_boundary_zero_locales(monkeypatch):
    form = _init_with_locales(monkeypatch, [])
    assert form.fields["subject"].help_text == ""

def test_V2_305_BB_04_boundary_one_locale(monkeypatch):
    form = _init_with_locales(monkeypatch, ["en"])
    assert form.fields["subject"].help_text == ""

def test_V2_305_BB_05_near_boundary_two_locales(monkeypatch):
    form = _init_with_locales(monkeypatch, ["en", "de"])
    assert "multiple languages" in str(form.fields["subject"].help_text)
