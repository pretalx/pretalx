"""V2-118 (LanguageWidgetMixin.optgroups) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.choices, value
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): name, attrs
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from django.conf import settings
from pretalx.orga.forms.widgets import LanguageWidgetMixin

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_widget_bva(choices):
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
    assert LanguageWidgetMixin.optgroups(_make_widget_bva([]), "locale", []) == []

def test_V2_118_BB_07(monkeypatch):
    monkeypatch.setattr(settings, "LANGUAGES_INFORMATION", {"en": {"official": True}})
    groups = LanguageWidgetMixin.optgroups(
        _make_widget_bva([("en", "English")]), "locale", []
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
        _make_widget_bva([("en", "English"), ("de", "German")]), "locale", ["en", "de"]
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
        _make_widget_bva([("en", "English"), ("vi", "Vietnamese")]), "locale", []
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
        _make_widget_bva([("en", "English"), ("vi", "Vietnamese")]), "locale", ["en"]
    )
    assert groups[0][1][0]["selected"] is True
    assert groups[1][1][0]["selected"] is False

def test_V2_118_BB_11(monkeypatch):
    monkeypatch.setattr(
        settings,
        "LANGUAGES_INFORMATION",
        {"en": {"official": True}, "vi": {"official": False}},
    )
    groups = LanguageWidgetMixin.optgroups(
        _make_widget_bva([("en", "English"), ("vi", "Vietnamese")]),
        "locale",
        ["en", "vi"],
    )
    assert groups[0][1][0]["selected"] is True
    assert groups[1][1][0]["selected"] is True
