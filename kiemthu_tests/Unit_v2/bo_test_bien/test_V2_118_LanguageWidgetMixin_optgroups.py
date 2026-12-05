"""V2-118 (LanguageWidgetMixin.optgroups) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self.choices`, `value` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-118 (LanguageWidgetMixin.optgroups) — Bộ test Giá trị biên & Cận biên
from types import SimpleNamespace
import pytest
from django.conf import settings

from pretalx.orga.forms.widgets import LanguageWidgetMixin

pytestmark = pytest.mark.unit


def _make_widget(choices):
    return SimpleNamespace(
        choices=choices,
        official_group_label="Official",
        community_label="Community",
        create_option=lambda name, value, label, selected, index, attrs=None: {
            "value": value,
            "selected": selected,
            "index": index,
        },
    )


def test_V2_118_BB_06(monkeypatch):
    monkeypatch.setattr(settings, "LANGUAGES_INFORMATION", {"en": {"official": True}})
    assert LanguageWidgetMixin.optgroups(_make_widget([]), "locale", []) == []


def test_V2_118_BB_07(monkeypatch):
    monkeypatch.setattr(settings, "LANGUAGES_INFORMATION", {"en": {"official": True}})
    groups = LanguageWidgetMixin.optgroups(
        _make_widget([("en", "English")]), "locale", []
    )
    assert len(groups) == 1
    assert groups[0][1] == [{"value": "en", "selected": False, "index": 0}]


def test_V2_118_BB_08(monkeypatch):
    monkeypatch.setattr(
        settings,
        "LANGUAGES_INFORMATION",
        {"en": {"official": True}, "de": {"official": True}},
    )
    groups = LanguageWidgetMixin.optgroups(
        _make_widget([("en", "English"), ("de", "German")]), "locale", ["en", "de"]
    )
    assert len(groups) == 1
    assert groups[0][1] == [
        {"value": "en", "selected": True, "index": 0},
        {"value": "de", "selected": True, "index": 1},
    ]


def test_V2_118_BB_09(monkeypatch):
    monkeypatch.setattr(
        settings,
        "LANGUAGES_INFORMATION",
        {"en": {"official": True}, "vi": {"official": False}},
    )
    groups = LanguageWidgetMixin.optgroups(
        _make_widget([("en", "English"), ("vi", "Vietnamese")]), "locale", []
    )
    assert groups[0][1][0]["selected"] is False
    assert groups[1][1][0]["selected"] is False


def test_V2_118_BB_10(monkeypatch):
    monkeypatch.setattr(
        settings,
        "LANGUAGES_INFORMATION",
        {"en": {"official": True}, "vi": {"official": False}},
    )
    groups = LanguageWidgetMixin.optgroups(
        _make_widget([("en", "English"), ("vi", "Vietnamese")]), "locale", ["en"]
    )
    assert groups[0][1][0]["selected"] is True
    assert groups[1][1][0]["selected"] is False
