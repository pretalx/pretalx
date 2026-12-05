"""V2-118 (LanguageWidgetMixin.optgroups) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.choices`, `value`, `attrs` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-118 (LanguageWidgetMixin.optgroups) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from django.conf import settings

from pretalx.orga.forms.widgets import LanguageWidgetMixin

pytestmark = pytest.mark.unit


def _make_widget(choices):
    def create_option(name, value, label, selected, index, attrs=None):
        return {
            "name": name,
            "value": value,
            "label": label,
            "selected": selected,
            "index": index,
            "attrs": attrs,
        }

    return SimpleNamespace(
        choices=choices,
        official_group_label="Official",
        community_label="Community",
        create_option=create_option,
    )


def test_V2_118_BB_01(monkeypatch):
    monkeypatch.setattr(
        settings,
        "LANGUAGES_INFORMATION",
        {"en": {"official": True}, "vi": {"official": False}},
    )
    widget = _make_widget([])
    assert LanguageWidgetMixin.optgroups(widget, "locale", []) == []


def test_V2_118_BB_02(monkeypatch):
    monkeypatch.setattr(
        settings, "LANGUAGES_INFORMATION", {"en": {"official": True}}
    )
    widget = _make_widget([("en", "English")])
    groups = LanguageWidgetMixin.optgroups(widget, "locale", ["en"])
    assert len(groups) == 1
    label, options, idx = groups[0]
    assert label == "Official"
    assert idx == 0
    assert options == [
        {
            "name": "locale",
            "value": "en",
            "label": "English",
            "selected": True,
            "index": 0,
            "attrs": None,
        }
    ]


def test_V2_118_BB_03(monkeypatch):
    monkeypatch.setattr(
        settings, "LANGUAGES_INFORMATION", {"vi": {"official": False}}
    )
    widget = _make_widget([("vi", "Vietnamese")])
    groups = LanguageWidgetMixin.optgroups(widget, "locale", [])
    assert len(groups) == 1
    label, options, idx = groups[0]
    assert label == "Community"
    assert idx == 0
    assert options[0]["selected"] is False


def test_V2_118_BB_04(monkeypatch):
    monkeypatch.setattr(
        settings,
        "LANGUAGES_INFORMATION",
        {"en": {"official": True}, "vi": {"official": False}},
    )
    widget = _make_widget([("en", "English"), ("vi", "Vietnamese")])
    groups = LanguageWidgetMixin.optgroups(
        widget, "locale", ["vi"], attrs={"class": "lang"}
    )
    assert len(groups) == 2
    assert groups[0][0] == "Official" and groups[0][2] == 0
    assert groups[0][1][0]["selected"] is False
    assert groups[0][1][0]["attrs"] == {"class": "lang"}
    assert groups[1][0] == "Community" and groups[1][2] == 1
    assert groups[1][1][0]["selected"] is True
    assert groups[1][1][0]["attrs"] == {"class": "lang"}


def test_V2_118_BB_05(monkeypatch):
    monkeypatch.setattr(settings, "LANGUAGES_INFORMATION", {"en": {"official": True}})
    widget = _make_widget([("xx", "Unknown")])
    with pytest.raises(KeyError):
        LanguageWidgetMixin.optgroups(widget, "locale", [])
