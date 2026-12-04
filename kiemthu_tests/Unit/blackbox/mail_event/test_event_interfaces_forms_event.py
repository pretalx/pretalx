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


# ---------- EventForm.__init__ (U106) ----------


@pytest.mark.django_db
def test_U106_BB_01(event, fonts):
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


@pytest.mark.django_db
def test_U106_BB_02(event, fonts, hidden_locale):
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


@pytest.mark.django_db
def test_U106_BB_03(event, fonts, hidden_locale):
    fonts({})
    hidden_locale("yy", in_plugins=False)
    event.feature_flags["show_featured"] = "always"
    form = EventForm(instance=event, is_administrator=True)
    assert "yy" not in _locale_codes(form)
    assert "featured_sessions_text" in form.fields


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


# ---------- EventForm._init_attendee_signup_fields (U349) ----------


def _signup_form(event, mocker, use_tracks):
    mocker.patch.object(mod, "get_fonts", return_value={})
    event.feature_flags["use_tracks"] = use_tracks
    return EventForm(instance=event)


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


@pytest.mark.django_db
def test_U349_BB_03(event, mocker):
    form = _signup_form(event, mocker, use_tracks=True)
    assert form.initial["attendee_signup_types"] == []
    assert form.initial["attendee_signup_tracks"] == []


@pytest.mark.django_db
def test_U349_BB_04(event, mocker):
    a = TrackFactory(event=event, attendee_signup_required=True)
    b = TrackFactory(event=event)
    form = _signup_form(event, mocker, use_tracks=True)
    assert set(form.fields["attendee_signup_tracks"].queryset) == {a, b}
    assert form.initial["attendee_signup_tracks"] == [a.pk]


# ---------- BaseEventExtraLinkFormSet.save_new (U350) ----------


@pytest.mark.django_db
@pytest.mark.parametrize("commit", [True, False], ids=["U350-BB-01", "U350-BB-02"])
def test_extra_link_save_new(event, commit):
    data = {
        "extra_links-TOTAL_FORMS": "1", "extra_links-INITIAL_FORMS": "0",
        "extra_links-0-label_0": "Imprint", "extra_links-0-url": "https://x.org",
    }
    formset = EventFooterLinkFormset(data=data, instance=event, event=event, prefix="extra_links")
    form = formset.forms[0]
    assert form.is_valid(), form.errors
    before = EventExtraLink.objects.count()
    instance = formset.save_new(form, commit=commit)
    assert instance.role == "footer"
    if commit:
        assert instance.pk is not None
    else:
        assert instance.pk is None
        assert EventExtraLink.objects.count() == before


# ---------- EventWizardOrganiserForm.submitted_organiser (U282) ----------


@pytest.mark.django_db
@pytest.mark.parametrize(
    "data, expected",
    [({"organiser": "OWN"}, "OWN"), (None, None), ({}, None), ({"organiser": "999999"}, None)],
    ids=["U282-BB-01", "U282-BB-02", "U282-BB-03", "U282-BB-04"],
)
def test_submitted_organiser(user, data, expected):
    org = OrganiserFactory()
    if data and data.get("organiser") == "OWN":
        data = {"organiser": str(org.pk)}
    form = EventWizardOrganiserForm(data=data, user=user, organisers=Organiser.objects.all())
    assert form.submitted_organiser == (org if expected else None)


# ---------- EventWizardPluginForm.__init__ (U141) ----------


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


@pytest.mark.parametrize("dummy", [4, 5], ids=["U141-BB-04", "U141-BB-05"])
def test_plugin_form_no_plugins(grouped, dummy):
    grouped({})
    form = EventWizardPluginForm()
    assert form.grouped_plugins == {}
    assert "plugins" not in form.fields


def test_U141_BB_06(grouped):
    a = _plugin("pretalx_a")
    grouped({("feature", "Features"): [a]})
    field = EventWizardPluginForm().fields["plugins"]
    assert isinstance(field, forms.MultipleChoiceField) and field.required is False
    assert field.choices == [("Features", [("pretalx_a", a.name)])]
    assert field.initial == []


def test_U141_BB_07(grouped):
    a, b = _plugin("pretalx_a"), _plugin("pretalx_b")
    grouped({("g1", "Group 1"): [a], ("g2", "Group 2"): [b]})
    field = EventWizardPluginForm().fields["plugins"]
    assert [c[0] for c in field.choices] == ["Group 1", "Group 2"]
    assert list(field.widget.plugins.values()) == [a, b]
