"""V2-003 (SpeakerProfileForm.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): is_orga & số named_locales
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Input [self, event, name, with_email, essential_only, is_orga] → instance, with_email & essential_only, Input [self, event, name, with_email, essential_only, is_orga] → fallback locale (user.locale thuộc event.locales), tên khởi tạo, field_configuration, gợi ý biography, is_orga với internal_notes, bound & lỗi availabilities, read_only
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.person.interfaces.forms import profile as profile_forms
from pretalx.person.interfaces.forms.profile import SpeakerProfileForm
from pretalx.person.interfaces.forms.widgets import BiographyWidget
from pretalx.person.models import SpeakerProfile

_LOCALE_NAMES = {
    "en": "English",
    "de": "Deutsch",
    "fr": "Français",
}


class _DummyQuery:
    def __init__(self, items=()):
        self._items = list(items)

    def all(self):
        return list(self._items)

    def filter(self, *args, **kwargs):
        return self

    def values_list(self, *args, **kwargs):
        return list(self._items)

    def __iter__(self):
        return iter(self._items)


def _make_event(*, locales=("en", "de"), locale="en", availabilities=False, profile_fields=()):
    cfp_fields = {}
    if availabilities:
        cfp_fields["availabilities"] = {"visibility": "optional"}
    return SimpleNamespace(
        pk=1,
        locale=locale,
        locales=list(locales),
        named_locales=[(loc, _LOCALE_NAMES.get(loc, loc)) for loc in locales],
        timezone="UTC",
        tz=dt.UTC,
        date_from=dt.date(2026, 6, 10),
        date_to=dt.date(2026, 6, 12),
        valid_availabilities=_DummyQuery(),
        cfp=SimpleNamespace(
            fields=cfp_fields,
            settings={"count_length_in": "chars"},
            require_availabilities=False,
        ),
        cfp_flow=SimpleNamespace(
            get_step_config=lambda step: {"fields": list(profile_fields)},
        ),
    )


def _make_profile(monkeypatch, *, pk=1, user=None, name="", biography="", other_bios=()):
    monkeypatch.setattr(
        SpeakerProfile,
        "availabilities",
        property(lambda s: _DummyQuery()),
    )
    monkeypatch.setattr(
        SpeakerProfile,
        "validate_unique",
        lambda self, exclude=None: None,
    )
    monkeypatch.setattr(
        profile_forms,
        "other_speaker_profiles",
        lambda inst: _DummyQuery(other_bios),
    )
    profile = SpeakerProfile(pk=pk, name=name, biography=biography)
    profile._state.adding = pk is None
    profile._state.fields_cache["user"] = user
    profile._state.fields_cache["profile_picture"] = None
    return profile


# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def test_V2_003_BB_01(monkeypatch):
    event = _make_event(
        profile_fields=[{"key": "biography", "label": "Về bạn"}],
    )
    user = SimpleNamespace(pk=10, name="ProUser", email="u@x.org", locale="de")
    profile = _make_profile(monkeypatch, pk=1, user=user, name="Pro", biography="Bio")
    form = SpeakerProfileForm(instance=profile, event=event, is_orga=True)
    assert form.fields["name"].initial == "Pro"
    email = form.fields["email"]
    assert email.widget.attrs["placeholder"] == "u@x.org"
    assert email.help_text == "Leave empty to use the account email address (u@x.org)."
    assert form.fields["locale"].choices[0] == ("", "Automatic (Deutsch)")
    assert "internal_notes" in form.fields
    assert str(form.fields["biography"].label) == "Về bạn"
    assert not isinstance(form.fields["biography"].widget, BiographyWidget)


def test_V2_003_BB_02(monkeypatch):
    event = _make_event()
    user = SimpleNamespace(pk=11, name="UserName", email="u@x.org", locale="en")
    profile = _make_profile(
        monkeypatch,
        pk=2,
        user=user,
        name="",
        biography="",
        other_bios=[(9, "PastConf", "Old bio")],
    )
    form = SpeakerProfileForm(
        instance=profile,
        event=event,
        with_email=False,
        field_configuration=[{"key": "biography"}, {"key": "name"}],
    )
    assert not {"email", "locale", "internal_notes"} & set(form.fields)
    assert form.fields["name"].initial == "UserName"
    assert list(form.fields)[:2] == ["biography", "name"]
    widget = form.fields["biography"].widget
    assert isinstance(widget, BiographyWidget)
    assert any(s["biography"] == "Old bio" and "event_name" in s for s in widget.suggestions)


def test_V2_003_BB_03(monkeypatch):
    event = _make_event(availabilities=True)
    profile = _make_profile(monkeypatch, pk=3, user=None, name="Mgd")
    form = SpeakerProfileForm(
        data={"availabilities": "{not json", "name": "x"},
        instance=profile,
        event=event,
        is_orga=True,
        read_only=True,
    )
    assert form.fields["name"].disabled is True
    assert form.fields["name"].initial == "Mgd"
    assert "placeholder" not in form.fields["email"].widget.attrs
    assert form.fields["locale"].choices[0] == ("", "Automatic (English)")
    assert "internal_notes" in form.fields
    # SAI_BANG_B: read_only vô hiệu hoá field nên dữ liệu JSON sai bị bỏ qua, không copy data
    assert "availabilities" not in form.errors
    assert form.data["availabilities"] == "{not json"


def test_V2_003_BB_04(monkeypatch):
    _make_profile(monkeypatch, pk=None)
    form = SpeakerProfileForm(event=_make_event(), name="Neu")
    assert not {"email", "locale"} & set(form.fields)
    assert form.fields["name"].initial == "Neu"
    assert form.user is None
    assert "internal_notes" not in form.fields


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_003_BB_07(monkeypatch):
    event = _make_event()
    user = SimpleNamespace(pk=12, name="User", email="", locale="de")
    profile = _make_profile(monkeypatch, pk=4, user=user)
    form = SpeakerProfileForm(instance=profile, event=event, is_orga=True)
    choices = list(form.fields["locale"].choices)
    assert choices[0] == ("", "Automatic (Deutsch)")
    assert choices[1:] == list(event.named_locales)
    assert "internal_notes" in form.fields


def test_V2_003_BB_06(monkeypatch):
    event = _make_event(locales=("en",))
    profile = _make_profile(monkeypatch, pk=5, user=SimpleNamespace(pk=13, name="U", email="", locale="en"))
    form = SpeakerProfileForm(instance=profile, event=event, is_orga=True)
    assert "locale" not in form.fields


def test_V2_003_BB_05(monkeypatch):
    event = _make_event(locales=())
    profile = _make_profile(monkeypatch, pk=6, user=SimpleNamespace(pk=14, name="U", email="", locale="en"))
    form = SpeakerProfileForm(instance=profile, event=event, is_orga=True)
    assert "locale" not in form.fields
