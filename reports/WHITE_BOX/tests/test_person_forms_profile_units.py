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


@pytest.mark.parametrize(
    ("raw_locale", "expected"),
    (
        ("de", "de"),
        ("", None),
        (None, None),
    ),
)
def test_speaker_profile_form_clean_locale(raw_locale, expected):
    form = profile_forms.SpeakerProfileForm.__new__(profile_forms.SpeakerProfileForm)
    form.cleaned_data = {"locale": raw_locale}

    assert form.clean_locale() == expected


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


def test_speaker_merge_form_init_populates_diff_items(monkeypatch):
    event = _make_event(
        locales=("en", "de"),
        named_locales=(("en", "English"), ("de", "German")),
    )
    questions = [
        SimpleNamespace(pk=1, question="Dietary?"),
        SimpleNamespace(pk=2, question="T-shirt?"),
        SimpleNamespace(pk=3, question="Travel?"),
    ]
    monkeypatch.setattr(
        profile_forms, "active_questions", lambda ev, target=None: questions
    )
    monkeypatch.setattr(
        profile_forms,
        "cfp_field_label",
        lambda ev, field, default=None: default,
    )

    def make_answers(mapping):
        return SimpleNamespace(
            filter=lambda **kwargs: SimpleNamespace(
                select_related=lambda *args: [
                    SimpleNamespace(question_id=qid, answer_string=ans)
                    for qid, ans in mapping.items()
                ]
            )
        )

    merged = SimpleNamespace(
        event=event,
        name="Merged",
        biography="Bio M",
        email="m@example.com",
        locale="de",
        profile_picture_id=10,
        profile_picture=SimpleNamespace(pk=10),
        availabilities=SimpleNamespace(all=lambda: ["avail-m"]),
        answers=make_answers({1: "Vegan", 2: "M"}),
    )
    survivor = SimpleNamespace(
        event=event,
        name="Survivor",
        biography="Bio S",
        email="s@example.com",
        locale="en",
        profile_picture_id=None,
        profile_picture=None,
        availabilities=SimpleNamespace(all=lambda: []),
        answers=make_answers({1: "Vegetarian"}),
    )

    form = profile_forms.SpeakerMergeForm(merged=merged, survivor=survivor)
    item_names = [item["field"].name for item in form.items]

    assert "name" in item_names
    assert "biography" in item_names
    assert "email" in item_names
    assert "locale" in item_names
    assert "picture" in item_names
    assert "availability" in item_names
    assert "question_1" in item_names
    assert "question_2" in item_names
    assert "question_3" not in item_names


def test_speaker_merge_form_init_omits_picture_and_availability_when_empty(monkeypatch):
    event = _make_event()
    monkeypatch.setattr(profile_forms, "active_questions", lambda ev, target=None: [])
    monkeypatch.setattr(
        profile_forms,
        "cfp_field_label",
        lambda ev, field, default=None: default,
    )

    empty_answers = SimpleNamespace(
        filter=lambda **kwargs: SimpleNamespace(select_related=lambda *args: [])
    )
    merged = SimpleNamespace(
        event=event,
        name="",
        biography="",
        email="",
        locale="",
        profile_picture_id=None,
        profile_picture=None,
        availabilities=SimpleNamespace(all=lambda: []),
        answers=empty_answers,
    )
    survivor = SimpleNamespace(
        event=event,
        name="",
        biography="",
        email="",
        locale="",
        profile_picture_id=None,
        profile_picture=None,
        availabilities=SimpleNamespace(all=lambda: []),
        answers=empty_answers,
    )

    form = profile_forms.SpeakerMergeForm(merged=merged, survivor=survivor)

    assert form.items == []
