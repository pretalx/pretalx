# U349 (EventForm._init_attendee_signup_fields) — Bộ test Phân hoạch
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
def test_U349_BB_01(event, mocker):
    event.submission_types.exclude(pk=event.cfp.default_type_id).delete()
    req = SubmissionTypeFactory(event=event, attendee_signup_required=True)
    form = _signup_form(event, mocker, use_tracks=False)
    assert set(form.fields["attendee_signup_types"].queryset) == set(event.submission_types.all())
    assert form.fields["attendee_signup_types"].queryset.count() == 2
    assert form.initial["attendee_signup_types"] == [req.pk]
    assert "attendee_signup_tracks" not in form.fields


@pytest.mark.django_db
def test_U349_BB_02(event, mocker):
    a, b = TrackFactory(event=event), TrackFactory(event=event)
    form = _signup_form(event, mocker, use_tracks=True)
    assert set(form.fields["attendee_signup_tracks"].queryset) == {a, b}
    assert form.initial["attendee_signup_types"] == []
    assert form.initial["attendee_signup_tracks"] == []
