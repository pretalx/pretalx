# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-003` (`SpeakerProfileForm.__init__`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/person/interfaces/forms/profile.py` (dòng 31–150)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_003_SpeakerProfileForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 31`, `E = 45`, `V(G) = 16`, `C2 = 30/30 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-003-WB-01 | `START → 1 → 2 → 3 → 4 → 6 → 7 → 8 → 9 → 11 → 12 → 13 → 14 → 16 → 17 → 18 → 19 → 23 → 26 → 28 → EXIT` | L56→L57 (Đúng); L62→L63 (Đúng); L74→L75 (Đúng); L77→L78 (Đúng); L79→L80 (Đúng); L86→L87 (Đúng); L90→L91 (Đúng); L104→L105 (Đúng); L115→L116 (Đúng); L125→L145 (Sai); L145→L148 (Sai); L148→thoát hàm (Sai) |
| P2 | V2-003-WB-02 | `START → 1 → 2 → 3 → 5 → 6 → 10 → 11 → 15 → 16 → 17 → 18 → 20 → 21 → 20 → 23 → 24 → 25 → 26 → 27 → 28 → EXIT ; START → 1 → 2 → 3 → 5 → 6 → 10 → 11 → 15 → 16 → 17 → 18 → 20 → 21 → 22 → 20 → 23 → 24 → 25 → 26 → 27 → 28 → EXIT` | L56→L57 (Đúng); L62→L65 (Sai); L74→L84 (Sai); L86→L102 (Sai); L104→L105 (Đúng); L115→L121 (Sai); L121→L122 (lặp); L121→L125 (thoát vòng lặp); L122→L121 (Sai); L122→L123 (Đúng); L125→L132 (Đúng); L137→L138 (Đúng); L145→L146 (Đúng); L148→thoát hàm (Sai) |
| P3 | V2-003-WB-03 | `START → 1 → 3 → 5 → 6 → 10 → 11 → 15 → 16 → 18 → 20 → 21 → 20 → 23 → 26 → 27 → 28 → EXIT` | L56→L62 (Sai); L62→L65 (Sai); L74→L84 (Sai); L86→L102 (Sai); L104→L115 (Sai); L115→L121 (Sai); L121→L122 (lặp); L121→L125 (thoát vòng lặp); L122→L121 (Sai); L125→L145 (Sai); L145→L146 (Đúng); L148→thoát hàm (Sai) |
| P4 | V2-003-WB-04 | `START → 1 → 2 → 3 → 5 → 6 → 7 → 8 → 11 → 12 → 14 → 16 → 17 → 18 → 20 → 21 → 20 → 23 → 24 → 26 → 27 → 28 → EXIT ; START → 1 → 2 → 3 → 5 → 6 → 10 → 11 → 15 → 16 → 17 → 18 → 20 → 21 → 20 → 23 → 26 → 28 → EXIT ; START → 1 → 2 → 3 → 5 → 6 → 7 → 11 → 12 → 14 → 16 → 17 → 18 → 20 → 21 → 20 → 23 → 24 → 26 → 27 → 28 → EXIT` | L56→L57 (Đúng); L62→L65 (Sai); L74→L75 (Đúng); L74→L84 (Sai); L77→L78 (Đúng); L77→L86 (Sai); L79→L86 (Sai); L86→L102 (Sai); L86→L87 (Đúng); L90→L92 (Sai); L104→L105 (Đúng); L115→L121 (Sai); L121→L122 (lặp); L121→L125 (thoát vòng lặp); L122→L121 (Sai); L125→L132 (Đúng); L125→L145 (Sai); L137→L145 (Sai); L145→L146 (Đúng); L145→L148 (Sai); L148→thoát hàm (Sai) |
| P5 | V2-003-WB-05 | `START → 1 → 2 → 3 → 5 → 6 → 10 → 11 → 15 → 16 → 17 → 18 → 20 → 21 → 20 → 23 → 26 → 27 → 28 → 29 → EXIT` | L56→L57 (Đúng); L62→L65 (Sai); L74→L84 (Sai); L86→L102 (Sai); L104→L105 (Đúng); L115→L121 (Sai); L121→L122 (lặp); L121→L125 (thoát vòng lặp); L122→L121 (Sai); L125→L145 (Sai); L145→L146 (Đúng); L148→L149 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-003-WB-01 | P1 | `test_speaker_profile_form_init_orga_with_locale_email_and_field_configuration` | _patch_speaker_profile_form_deps(monkeypatch, field_configuration={0: {'key': 'name'}, 1:…; event = _make_event(locales=('en', 'de'), named_locales=(('en', 'English'), ('de', 'Germa…; user = SimpleNamespace(pk=10, name=… | assert form.fields['name'].initial == 'Profile Name'; assert form.fields['email'].widget.attrs['placeholder'] == 'u@example.com'; assert 'u@example.com' in str(form.fields['email'].help_text) (+7 assert) | L56→L57 (Đúng); L62→L63 (Đúng); L74→L75 (Đúng); L77→L78 (Đúng); L79→L80 (Đúng); L86→L87 (Đúng); L90→L91 (Đúng); L104→L105 (Đúng); L115→L116 (Đúng); L125→L145 (Sai); L145→L148 (Sai); L148→thoát hàm (Sai) | Pass |
| V2-003-WB-02 | P2 | `test_speaker_profile_form_init_without_email_or_locale_and_with_suggestions` | _patch_speaker_profile_form_deps(monkeypatch, label_map={'biography': 'Custom Bio Label'}…; event = _make_event(); user = SimpleNamespace(pk=10, name='User Name', email='', locale='en') (+4 thiết lập) | assert form.fields['name'].initial == 'User Name'; assert 'email' not in form.fields; assert 'locale' not in form.fields (+4 assert) | L56→L57 (Đúng); L62→L65 (Sai); L74→L84 (Sai); L86→L102 (Sai); L104→L105 (Đúng); L115→L121 (Sai); L121→L122 (lặp); L121→L125 (thoát vòng lặp); L122→L121 (Sai); L122→L123 (Đúng); L125→L132 (Đúng); L137→L138 (Đúng); L145→L146 (Đúng); L148→thoát hàm (Sai) | Pass |
| V2-003-WB-03 | P3 | `test_speaker_profile_form_init_without_instance_or_event_and_with_existing_email_help` | _patch_speaker_profile_form_deps(monkeypatch, with_availabilities=False, with_avatar=Fals…; form = profile_forms.SpeakerProfileForm(event=None, name='Fallback Name') | assert form.fields['name'].initial == 'Fallback Name'; assert 'availabilities' not in form.fields; assert 'avatar' not in form.fields | L56→L62 (Sai); L62→L65 (Sai); L74→L84 (Sai); L86→L102 (Sai); L104→L115 (Sai); L115→L121 (Sai); L121→L122 (lặp); L121→L125 (thoát vòng lặp); L122→L121 (Sai); L125→L145 (Sai); L145→L146 (Đúng); L148→thoát hàm (Sai) | Pass |
| V2-003-WB-04 | P4 | `test_speaker_profile_form_init_orga_locale_fallback_and_empty_suggestions` | _patch_speaker_profile_form_deps(monkeypatch, suggestions=[]); event = _make_event(locales=('en', 'de'), named_locales=(('en', 'English'), ('de', 'Germa…; user = SimpleNamespace(pk=10, name='User', email='a@example.com'… | Khớp kiểm tra trong `test_speaker_profile_form_init_orga_locale_fallback_and_empty_suggestions` | L56→L57 (Đúng); L62→L65 (Sai); L74→L75 (Đúng); L74→L84 (Sai); L77→L78 (Đúng); L77→L86 (Sai); L79→L86 (Sai); L86→L102 (Sai); L86→L87 (Đúng); L90→L92 (Sai); L104→L105 (Đúng); L115→L121 (Sai); L121→L122 (lặp); L121→L125 (thoát vòng lặp); L122→L121 (Sai); L125→L132 (Đúng); L125→L145 (Sai); L137→L145 (Sai); L145→L146 (Đúng); L145→L148 (Sai); L148→thoát hàm (Sai) | Pass |
| V2-003-WB-05 | P5 | `test_speaker_profile_form_init_resets_invalid_availabilities_on_bound_form` | _patch_speaker_profile_form_deps(monkeypatch); event = _make_event(); form = profile_forms.SpeakerProfileForm(data={'name': 'Ada', 'availabilities': 'invalid-a… | assert form.data['availabilities'] == 'initial-avail' | L56→L57 (Đúng); L62→L65 (Sai); L74→L84 (Sai); L86→L102 (Sai); L104→L105 (Đúng); L115→L121 (Sai); L121→L122 (lặp); L121→L125 (thoát vòng lặp); L122→L121 (Sai); L125→L145 (Sai); L145→L146 (Đúng); L148→L149 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_003_SpeakerProfileForm___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_003_SpeakerProfileForm___init.py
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
```
