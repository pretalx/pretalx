"""V2-080 (EventForm.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): số phông chữ trả về từ get_fonts(instance)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): is_administrator, feature_flag show_featured, instance.custom_domain, trạng thái visible của ngôn ngữ, plugin_locales
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest
from django.conf import settings

from pretalx.event.interfaces.forms import event as mod
from pretalx.event.interfaces.forms.event import EventForm
from pretalx.event.models import Event
from pretalx.orga.forms.widgets import FontSelect

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===


class _DummyRelQuery:
    def __init__(self, pks=()):
        self._pks = list(pks)

    def all(self):
        return self

    def filter(self, **kwargs):
        return self

    def values_list(self, *args, **kwargs):
        return list(self._pks)


@pytest.fixture
def event(monkeypatch):
    monkeypatch.setattr(Event, "submission_types", property(lambda self: self._sub_types_qs))
    monkeypatch.setattr(Event, "tracks", property(lambda self: self._tracks_qs))
    monkeypatch.setattr(
        Event,
        "plugin_locales",
        property(lambda self: getattr(self, "_plugin_locales", [])),
    )
    ev = Event(
        slug="conf",
        name="Conf",
        locales="en",
        content_locales="en",
        custom_domain="",
        feature_flags={"show_featured": "always", "use_tracks": True},
    )
    ev.urls = SimpleNamespace(featured="/conf/featured/")
    ev._plugin_locales = []
    ev.available_content_locales = [("en", "English")]
    ev._sub_types_qs = _DummyRelQuery()
    ev._tracks_qs = _DummyRelQuery()
    return ev


FONT = {"src": "x"}


@pytest.fixture
def fonts(mocker):
    return lambda value: mocker.patch.object(mod, "get_fonts", return_value=value)


@pytest.fixture
def hidden_locale(mocker):
    def _setup(code, in_plugins):
        mocker.patch.object(settings, "LANGUAGES", [*settings.LANGUAGES, (code, code)])
        info = {
            **settings.LANGUAGES_INFORMATION,
            code: {"code": code, "name": code, "natural_name": code, "visible": False},
        }
        mocker.patch.object(settings, "LANGUAGES_INFORMATION", info)
        mocker.patch.object(
            Event,
            "plugin_locales",
            new_callable=mocker.PropertyMock,
            return_value=[code] if in_plugins else [],
        )

    return _setup


def _locale_codes(form):
    return [c[0] for c in form.fields["locales"].choices]


def test_V2_080_BB_01(event, fonts):
    fonts({})
    event.feature_flags["show_featured"] = "never"
    form = EventForm(instance=event, is_administrator=True)
    slug = form.fields["slug"]
    assert slug.disabled is False
    assert "administrator" not in str(slug.help_text)
    assert "featured_sessions_text" not in form.fields
    assert slug.widget.addon_before == f"{settings.SITE_URL}/"
    assert "en" in _locale_codes(form)
    assert "heading_font" not in form.fields and "text_font" not in form.fields
    assert form.initial["locales"] == event.locales


def test_V2_080_BB_02(event, fonts, hidden_locale):
    fonts({"Roboto": FONT})
    hidden_locale("xx", in_plugins=True)
    event.custom_domain = "https://conf.example.org"
    event.feature_flags["show_featured"] = "always"
    form = EventForm(instance=event)
    slug = form.fields["slug"]
    assert slug.disabled is True
    assert str(slug.help_text) == (
        "Please contact your administrator if you need to change the short name of your event."
    )
    assert "featured_sessions_text" in form.fields
    assert f'href="{event.urls.featured}"' in form.fields["show_featured"].help_text
    assert slug.widget.addon_before == "https://conf.example.org/"
    assert "xx" in _locale_codes(form)
    heading = form.fields["heading_font"]
    assert heading.choices == [("", "Titillium Web (Default)"), ("Roboto", "Roboto")]
    assert isinstance(heading.widget, FontSelect)


def test_V2_080_BB_03(event, fonts, hidden_locale):
    fonts({})
    hidden_locale("yy", in_plugins=False)
    event.feature_flags["show_featured"] = "always"
    form = EventForm(instance=event, is_administrator=True)
    assert "yy" not in _locale_codes(form)
    assert "featured_sessions_text" in form.fields


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


def test_V2_080_BB_04(event, fonts):
    fonts({})
    form = EventForm(instance=event)
    assert "heading_font" not in form.fields and "text_font" not in form.fields


def test_V2_080_BB_05(event, fonts):
    fonts({"Roboto": FONT})
    form = EventForm(instance=event)
    assert form.fields["heading_font"].choices == [("", "Titillium Web (Default)"), ("Roboto", "Roboto")]
    assert form.fields["text_font"].choices == [("", "Muli (Default)"), ("Roboto", "Roboto")]
    assert isinstance(form.fields["heading_font"].widget, FontSelect)
    assert isinstance(form.fields["text_font"].widget, FontSelect)


def test_V2_080_BB_06(event, fonts):
    fonts({"Zilla": FONT, "Arial": FONT})
    form = EventForm(instance=event)
    assert form.fields["heading_font"].choices[1:] == [("Arial", "Arial"), ("Zilla", "Zilla")]
