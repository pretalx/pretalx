"""V2-305 (WriteSessionMailForm.__init__) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `event.locales`, `filtered_submissions`, `has_filters` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-305 (WriteSessionMailForm.__init__) — Bộ test Phân hoạch (Equivalence Partitioning)
from types import SimpleNamespace

import pytest

from pretalx.mail.interfaces.forms import compose as compose_module
from pretalx.mail.interfaces.forms.compose import (
    WriteMailBaseForm,
    WriteSessionMailForm,
)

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
