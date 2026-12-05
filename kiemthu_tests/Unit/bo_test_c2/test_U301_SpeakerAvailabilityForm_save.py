# U301 (SpeakerAvailabilityForm.save) — Bộ test Hộp trắng (C2)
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


def test_speaker_availability_form_save_returns_none_when_uncleaned_or_missing_field():
    form = profile_forms.SpeakerAvailabilityForm.__new__(
        profile_forms.SpeakerAvailabilityForm
    )
    form.fields = {}
    assert form.save() is None

    form.cleaned_data = {"availabilities": ["slot"]}
    assert form.save() is None


def test_speaker_availability_form_save_persists_availabilities():
    speaker = SimpleNamespace(pk=3)
    field = _DummyAvailabilitiesField(required=False)
    form = profile_forms.SpeakerAvailabilityForm.__new__(
        profile_forms.SpeakerAvailabilityForm
    )
    form.speaker = speaker
    form.fields = {"availabilities": field}
    form.cleaned_data = {"availabilities": ["slot-1"]}

    result = form.save()

    assert result is speaker
    assert field.saved_calls == [(speaker, ["slot-1"])]
