# V2-118 (LanguageWidgetMixin.optgroups) — Bộ test Hộp trắng (C2)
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
            "name": name,
            "value": value,
            "label": label,
            "selected": selected,
            "index": index,
            "attrs": attrs,
        },
    )


def test_c2_empty_choices():
    """Phủ L71→L84 (vòng lặp 0 lần), L85→L89, L89→L85 (Sai cho cả 2 nhóm), L85→L91."""
    groups = LanguageWidgetMixin.optgroups(_make_widget([]), "locale", [])
    assert groups == []


def test_c2_only_official_choice(monkeypatch):
    """Phủ L71→L72 (lặp 1 lần), L73 official=True, L89→L90 (Đúng cho official) & L89→L85 (Sai cho community)."""
    monkeypatch.setattr(settings, "LANGUAGES_INFORMATION", {"en": {"official": True}})
    groups = LanguageWidgetMixin.optgroups(
        _make_widget([("en", "English")]), "locale", ["en"]
    )
    assert len(groups) == 1
    assert groups[0][0] == "Official"
    assert groups[0][2] == 0


def test_c2_only_community_choice(monkeypatch):
    """Phủ L73 official=False, L89→L85 (Sai cho official) & L89→L90 (Đúng cho community)."""
    monkeypatch.setattr(settings, "LANGUAGES_INFORMATION", {"vi": {}})
    groups = LanguageWidgetMixin.optgroups(
        _make_widget([("vi", "Vietnamese")]), "locale", []
    )
    assert len(groups) == 1
    assert groups[0][0] == "Community"
    assert groups[0][2] == 0


def test_c2_both_official_and_community(monkeypatch):
    """Phủ L71 lặp >= 2 lần, cả official và community đều không rỗng (L89→L90 Đúng 2 lần)."""
    monkeypatch.setattr(
        settings,
        "LANGUAGES_INFORMATION",
        {"en": {"official": True}, "vi": {"official": False}},
    )
    groups = LanguageWidgetMixin.optgroups(
        _make_widget([("en", "English"), ("vi", "Vietnamese")]),
        "locale",
        ["vi"],
        attrs={"id": "f"},
    )
    assert len(groups) == 2
    assert groups[0][0] == "Official" and groups[0][2] == 0
    assert groups[1][0] == "Community" and groups[1][2] == 1
