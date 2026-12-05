# U001 (SpeakerProfileForm.__init__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django import forms
from pretalx.person.interfaces.forms import profile as profile_forms
from pretalx.person.models import SpeakerProfile


pytestmark = pytest.mark.unit

class _DummyAvailabilitiesField(forms.Field):
    def __init__(self, *args, **kwargs):
        kwargs.pop("event", None)
        kwargs.pop("instance", None)
        super().__init__(*args, **kwargs)
        self.event = None
        self.instance = None
        self.saved_calls = []

    def set_initial_from_instance(self):
        self.initial = "initial-avail"

    def clean(self, value):
        if value == "invalid-avail":
            raise forms.ValidationError("bad availability")
        return value

    def save(self, speaker, value):
        self.saved_calls.append((speaker, value))

class _DummyAvatarField(forms.Field):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = None
        self.current_picture = None
        self.upload_only = False
        self.widget_data_set = False

    def set_widget_data(self):
        self.widget_data_set = True

def _make_event(*, locales=("en",), named_locales=(("en", "English"),), locale="en"):
    return SimpleNamespace(
        pk=1,
        locale=locale,
        locales=list(locales),
        named_locales=list(named_locales),
        cfp=SimpleNamespace(fields={}, require_availabilities=False),
    )

def _patch_speaker_profile_form_deps(
    monkeypatch,
    *,
    read_only=False,
    field_configuration=None,
    label_map=None,
    suggestions=(),
    with_availabilities=True,
    with_avatar=True,
):
    def fake_super_init(self, *args, **kwargs):
        forms.ModelForm.__init__(self, *args, **kwargs)
        self.read_only = read_only
        self.field_configuration = field_configuration
        if not with_availabilities:
            self.fields.pop("availabilities", None)
        if not with_avatar:
            self.fields.pop("avatar", None)

    monkeypatch.setattr(profile_forms.CfPFormMixin, "__init__", fake_super_init)
    monkeypatch.setattr(
        profile_forms.SpeakerProfileForm,
        "_update_cfp_texts",
        lambda self, field_name: None,
    )
    monkeypatch.setattr(
        profile_forms.SpeakerProfileForm,
        "_reorder_fields",
        lambda self, order: setattr(self, "_reordered", order),
        raising=False,
    )
    monkeypatch.setattr(
        profile_forms,
        "cfp_field_label",
        lambda event, field_name, default=None: (label_map or {}).get(
            field_name, default
        ),
    )
    monkeypatch.setattr(
        profile_forms,
        "other_speaker_profiles",
        lambda instance: SimpleNamespace(
            filter=lambda **kwargs: SimpleNamespace(
                values_list=lambda *args: list(suggestions)
            )
        ),
    )
    monkeypatch.setitem(
        profile_forms.SpeakerProfileForm.base_fields,
        "availabilities",
        _DummyAvailabilitiesField(required=False),
    )
    monkeypatch.setitem(
        profile_forms.SpeakerProfileForm.base_fields,
        "avatar",
        _DummyAvatarField(required=False),
    )


def test_speaker_profile_form_init_orga_with_locale_email_and_field_configuration(
    monkeypatch,
):
    _patch_speaker_profile_form_deps(
        monkeypatch,
        field_configuration={0: {"key": "name"}, 1: {"key": "email"}},
    )
    event = _make_event(
        locales=("en", "de"),
        named_locales=(("en", "English"), ("de", "German")),
        locale="en",
    )
    user = SimpleNamespace(pk=10, name="User Name", email="u@example.com", locale="fr")
    instance = SpeakerProfile(name="Profile Name", biography="Existing bio")
    instance._state.fields_cache["user"] = user
    instance._state.fields_cache["profile_picture"] = SimpleNamespace(pk=55)
    instance._state.adding = False

    form = profile_forms.SpeakerProfileForm(
        event=event,
        instance=instance,
        with_email=True,
        essential_only=False,
        is_orga=True,
    )

    assert form.fields["name"].initial == "Profile Name"
    assert form.fields["email"].widget.attrs["placeholder"] == "u@example.com"
    assert "u@example.com" in str(form.fields["email"].help_text)
    assert form.fields["locale"].choices[0][0] == ""
    assert "English" in str(form.fields["locale"].choices[0][1])
    assert form.fields["avatar"].current_picture is instance.profile_picture
    assert form.fields["avatar"].upload_only is True
    assert form.fields["avatar"].widget_data_set is True
    assert form._reordered == ["name", "email"]
    assert "internal_notes" in form.fields


def test_speaker_profile_form_init_without_email_or_locale_and_with_suggestions(
    monkeypatch,
):
    _patch_speaker_profile_form_deps(
        monkeypatch,
        label_map={"biography": "Custom Bio Label"},
        suggestions=[(9, "PastConf", "Old bio")],
    )
    event = _make_event()
    user = SimpleNamespace(pk=10, name="User Name", email="", locale="en")
    instance = SpeakerProfile(name="", biography="")
    instance._state.fields_cache["user"] = user
    instance._state.adding = True

    form = profile_forms.SpeakerProfileForm(
        event=event,
        instance=instance,
        with_email=False,
        is_orga=False,
    )

    assert form.fields["name"].initial == "User Name"
    assert "email" not in form.fields
    assert "locale" not in form.fields
    assert "internal_notes" not in form.fields
    assert form.fields["avatar"].current_picture is None
    assert form.fields["biography"].label == "Custom Bio Label"
    assert isinstance(form.fields["biography"].widget, profile_forms.BiographyWidget)


def test_speaker_profile_form_init_without_instance_or_event_and_with_existing_email_help(
    monkeypatch,
):
    _patch_speaker_profile_form_deps(
        monkeypatch,
        with_availabilities=False,
        with_avatar=False,
        suggestions=[],
    )
    form = profile_forms.SpeakerProfileForm(event=None, name="Fallback Name")

    assert form.fields["name"].initial == "Fallback Name"
    assert "availabilities" not in form.fields
    assert "avatar" not in form.fields


def test_speaker_profile_form_init_orga_locale_fallback_and_empty_suggestions(
    monkeypatch,
):
    _patch_speaker_profile_form_deps(monkeypatch, suggestions=[])
    event = _make_event(
        locales=("en", "de"),
        named_locales=(("en", "English"), ("de", "German")),
        locale="en",
    )
    user = SimpleNamespace(pk=10, name="User", email="a@example.com", locale="de")
    instance = SpeakerProfile(name="", biography="")
    instance._state.fields_cache["user"] = user
    profile_forms.SpeakerProfileForm.base_fields["email"].help_text = "Preset help"
    try:
        form = profile_forms.SpeakerProfileForm(
            event=event,
            instance=instance,
            with_email=True,
            is_orga=True,
        )
        assert form.fields["email"].help_text == "Preset help"
        assert "German" in str(form.fields["locale"].choices[0][1])

        form_no_user = profile_forms.SpeakerProfileForm(
            event=event,
            instance=SpeakerProfile(name="", biography=""),
            with_email=True,
            is_orga=False,
        )
        assert "placeholder" not in form_no_user.fields["email"].widget.attrs

        form_no_suggestions = profile_forms.SpeakerProfileForm(
            event=event,
            instance=instance,
            with_email=False,
            is_orga=False,
        )
        assert not isinstance(
            form_no_suggestions.fields["biography"].widget, profile_forms.BiographyWidget
        )
    finally:
        profile_forms.SpeakerProfileForm.base_fields["email"].help_text = ""


def test_speaker_profile_form_init_resets_invalid_availabilities_on_bound_form(
    monkeypatch,
):
    _patch_speaker_profile_form_deps(monkeypatch)
    event = _make_event()
    form = profile_forms.SpeakerProfileForm(
        data={"name": "Ada", "availabilities": "invalid-avail"},
        event=event,
    )

    assert form.data["availabilities"] == "initial-avail"
