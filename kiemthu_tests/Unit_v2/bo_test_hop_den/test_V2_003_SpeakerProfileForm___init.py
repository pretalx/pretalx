"""V2-003 (SpeakerProfileForm.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): is_orga & số named_locales
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Input [self, event, name, with_email, essential_only, is_orga] → instance, with_email & essential_only, Input [self, event, name, with_email, essential_only, is_orga] → fallback locale (user.locale thuộc event.locales), tên khởi tạo, field_configuration, gợi ý biography, is_orga với internal_notes, bound & lỗi availabilities, read_only
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest
from pretalx.person.interfaces.forms.profile import (
    SpeakerAvailabilityForm,
    SpeakerMergeForm,
    SpeakerProfileForm,
)
from pretalx.person.interfaces.forms.widgets import BiographyWidget
from tests.factories import (
    AnswerFactory,
    AvailabilityFactory,
    EventFactory,
    ProfilePictureFactory,
    QuestionFactory,
    SpeakerFactory,
    UserFactory,
)

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _event(locales=("en", "de"), availabilities=False):
    event = EventFactory(locales=list(locales), locale="en")
    if availabilities:
        event.cfp.fields["availabilities"] = {"visibility": "optional"}
        event.cfp.save()
    return event

def _avail_form(event, speaker, valid=True):
    start = f"{event.date_from}T10:00:00"
    end = f"{event.date_from}T12:00:00"
    data = {"availabilities": '{"availabilities": [{"start": "%s", "end": "%s"}]}' % (start, end)}
    form = SpeakerAvailabilityForm(data=data, event=event, speaker=speaker)
    if valid:
        assert form.is_valid(), form.errors
    return form

def _items(form):
    return {item["field"].name: item for item in form.items}

@pytest.mark.django_db
def test_U001_BB_01():
    event = _event()
    event.cfp_flow.update_field_config("profile", "biography", label="Về bạn")
    event = type(event).objects.get(pk=event.pk)
    user = UserFactory(email="u@x.org", locale="de")
    profile = SpeakerFactory(user=user, event=event, name="Pro")
    form = SpeakerProfileForm(instance=profile, event=event, is_orga=True)
    assert form.fields["name"].initial == "Pro"
    email = form.fields["email"]
    assert email.widget.attrs["placeholder"] == "u@x.org"
    assert email.help_text == "Leave empty to use the account email address (u@x.org)."
    assert form.fields["locale"].choices[0] == ("", "Automatic (Deutsch)")
    assert "internal_notes" in form.fields
    assert str(form.fields["biography"].label) == "Về bạn"
    assert not isinstance(form.fields["biography"].widget, BiographyWidget)

@pytest.mark.django_db
def test_U001_BB_02():
    event = _event()
    user = UserFactory(name="UserName")
    SpeakerFactory(user=user, biography="Old bio")
    profile = SpeakerFactory(user=user, event=event, name="", biography="")
    form = SpeakerProfileForm(
        instance=profile, event=event, with_email=False,
        field_configuration=[{"key": "biography"}, {"key": "name"}],
    )
    assert not {"email", "locale", "internal_notes"} & set(form.fields)
    assert form.fields["name"].initial == "UserName"
    assert list(form.fields)[:2] == ["biography", "name"]
    widget = form.fields["biography"].widget
    assert isinstance(widget, BiographyWidget)
    assert any(s["biography"] == "Old bio" and "event_name" in s for s in widget.suggestions)

@pytest.mark.django_db
def test_U001_BB_03():
    event = _event(availabilities=True)
    profile = SpeakerFactory(user=None, event=event, name="Mgd")
    form = SpeakerProfileForm(
        data={"availabilities": "{not json", "name": "x"},
        instance=profile, event=event, is_orga=True, read_only=True,
    )
    assert form.fields["name"].disabled is True
    assert form.fields["name"].initial == "Mgd"
    assert "placeholder" not in form.fields["email"].widget.attrs
    assert form.fields["locale"].choices[0] == ("", "Automatic (English)")
    assert "internal_notes" in form.fields
    # SAI_BANG_B: read_only vô hiệu hoá field nên dữ liệu JSON sai bị bỏ qua, không copy data
    assert "availabilities" not in form.errors
    assert form.data["availabilities"] == "{not json"

@pytest.mark.django_db
def test_U001_BB_04():
    form = SpeakerProfileForm(event=_event(), name="Neu")
    assert not {"email", "locale"} & set(form.fields)
    assert form.fields["name"].initial == "Neu"
    assert form.user is None
    assert "internal_notes" not in form.fields

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.django_db
def test_U001_BB_05():
    event = _event()
    profile = SpeakerFactory(user=UserFactory(locale="de"), event=event)
    form = SpeakerProfileForm(instance=profile, event=event, is_orga=True)
    choices = list(form.fields["locale"].choices)
    assert choices[0] == ("", "Automatic (Deutsch)")
    assert choices[1:] == list(event.named_locales)
    assert "internal_notes" in form.fields

@pytest.mark.django_db
def test_U001_BB_06():
    event = _event(locales=("en",))
    profile = SpeakerFactory(event=event)
    form = SpeakerProfileForm(instance=profile, event=event, is_orga=True)
    assert "locale" not in form.fields


@pytest.mark.django_db
def test_V2_003_BB_07():
    event = _event(locales=())
    profile = SpeakerFactory(event=event)
    form = SpeakerProfileForm(instance=profile, event=event, is_orga=True)
    assert "locale" not in form.fields
