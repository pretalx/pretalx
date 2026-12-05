# U141 (EventWizardPluginForm.__init__) — Bộ test Phân hoạch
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


def test_U141_BB_01(grouped):
    grouped({("feature", "Features"): [_plugin("pretalx_a"), _plugin("pretalx_b")]})
    field = EventWizardPluginForm().fields["plugins"]
    assert isinstance(field, forms.MultipleChoiceField)
    assert field.required is False and field.initial == []


@pytest.mark.parametrize(
    "source_plugins, expected",
    [(["pretalx_a"], ["pretalx_a"]), (["pretalx_x"], [])],
    ids=["U141-BB-02", "U141-BB-03"],
)
def test_plugin_form_copy_initial(grouped, source_plugins, expected):
    grouped({("feature", "Features"): [_plugin("pretalx_a"), _plugin("pretalx_b")]})
    source = SimpleNamespace(plugin_list=source_plugins)
    assert EventWizardPluginForm(copy_from_event=source).fields["plugins"].initial == expected


@pytest.mark.parametrize('dummy', [4], ids=['U141-BB-04'])
def test_plugin_form_no_plugins(grouped, dummy):
    grouped({})
    form = EventWizardPluginForm()
    assert form.grouped_plugins == {}
    assert "plugins" not in form.fields
