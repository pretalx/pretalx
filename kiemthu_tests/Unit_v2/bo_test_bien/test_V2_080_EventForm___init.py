"""V2-080 (EventForm.__init__) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: get_fonts(instance) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U106 (EventForm.__init__) — Bộ test Biên & Cận biên


from types import SimpleNamespace


import pytest


from django import forms


from django.conf import settings


from pretalx.orga.forms.widgets import FontSelect


from pretalx.event.interfaces.forms import event as mod


from pretalx.event.interfaces.forms.event import (
    EventFooterLinkFormset,
    EventForm,
    EventWizardOrganiserForm,
    EventWizardPluginForm,
)


from pretalx.event.models import Event, Organiser


from pretalx.event.models.event import EventExtraLink


from tests.factories import OrganiserFactory, SubmissionTypeFactory, TrackFactory


from tests.factories import EventFactory, OrganiserFactory, UserFactory


@pytest.fixture
def organiser(db):
    return OrganiserFactory()


@pytest.fixture
def event(organiser):
    return EventFactory(organiser=organiser, name="Conf")


@pytest.fixture
def user(db):
    return UserFactory()


FONT = {"src": "x"}


@pytest.fixture
def fonts(mocker):
    return lambda value: mocker.patch.object(mod, "get_fonts", return_value=value)


@pytest.fixture
def hidden_locale(mocker):
    def _setup(code, in_plugins):
        mocker.patch.object(settings, "LANGUAGES", [*settings.LANGUAGES, (code, code)])
        info = {**settings.LANGUAGES_INFORMATION, code: {"code": code, "name": code, "natural_name": code, "visible": False}}
        mocker.patch.object(settings, "LANGUAGES_INFORMATION", info)
        mocker.patch.object(
            Event, "plugin_locales", new_callable=mocker.PropertyMock,
            return_value=[code] if in_plugins else [],
        )
    return _setup


def _locale_codes(form):
    return [c[0] for c in form.fields["locales"].choices]


def _signup_form(event, mocker, use_tracks):
    mocker.patch.object(mod, "get_fonts", return_value={})
    event.feature_flags["use_tracks"] = use_tracks
    return EventForm(instance=event)


def _plugin(module):
    return SimpleNamespace(module=module, name=module.upper())


@pytest.fixture
def grouped(mocker):
    return lambda value: mocker.patch.object(mod, "get_all_plugins_grouped", return_value=value)


@pytest.mark.django_db
def test_U106_BB_04(event, fonts):
    fonts({})
    form = EventForm(instance=event)
    assert "heading_font" not in form.fields and "text_font" not in form.fields


@pytest.mark.django_db
def test_U106_BB_05(event, fonts):
    fonts({"Roboto": FONT})
    form = EventForm(instance=event)
    assert form.fields["heading_font"].choices == [("", "Titillium Web (Default)"), ("Roboto", "Roboto")]
    assert form.fields["text_font"].choices == [("", "Muli (Default)"), ("Roboto", "Roboto")]
    assert isinstance(form.fields["heading_font"].widget, FontSelect)
    assert isinstance(form.fields["text_font"].widget, FontSelect)


@pytest.mark.django_db
def test_U106_BB_06(event, fonts):
    fonts({"Zilla": FONT, "Arial": FONT})
    form = EventForm(instance=event)
    assert form.fields["heading_font"].choices[1:] == [("Arial", "Arial"), ("Zilla", "Zilla")]
