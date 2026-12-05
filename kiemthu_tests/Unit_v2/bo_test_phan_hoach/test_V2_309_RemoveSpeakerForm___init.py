"""V2-309 (RemoveSpeakerForm.__init__) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: can_delete_profile (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U358 (RemoveSpeakerForm.__init__) — Bộ test Phân hoạch
import pytest
from i18nfield.strings import LazyI18nString
from pretalx.mail.domain.template import mail_template_by_role
from pretalx.mail.enums import MailTemplateRoles
from pretalx.orga.forms.submission import AddSpeakerForm, RemoveSpeakerForm
from pretalx.person.enums import SpeakerProfileOrigin
from tests.factories import SpeakerFactory, SubmissionFactory
from tests.factories import EventFactory, TeamFactory, UserFactory
from tests.utils import make_orga_user


@pytest.fixture
def event():
    return EventFactory(name="Demo")

@pytest.fixture
def orga_user(event):
    return make_orga_user(event)

@pytest.fixture
def make_reviewer(event):
    """Tạo user thuộc một team reviewer của event."""

    def _make(tracks=(), user=None, **team_kwargs):
        team_kwargs.setdefault("can_change_submissions", False)
        team = TeamFactory(
            organiser=event.organiser, all_events=True, is_reviewer=True, **team_kwargs
        )
        user = user or UserFactory()
        team.members.add(user)
        if tracks:
            team.limit_tracks.set(tracks)
        return user

    return _make


MOD = "pretalx.orga.forms.submission"

def set_locales(event, locales, locale="en"):
    event.locales = locales
    event.locale = locale
    event.save()
    event.__dict__.pop("named_locales", None)

def set_template(event, role, subject, text):
    tpl = mail_template_by_role(event, role)
    tpl.subject = LazyI18nString(subject)
    tpl.text = LazyI18nString(text)
    tpl.save()

def _bound_form(event, data):
    form = AddSpeakerForm(event=event, data={})
    form.cleaned_data = data
    return form


def test_U358_BB_01():
    form = RemoveSpeakerForm(can_delete_profile=True)
    assert "delete_profile" in form.fields
    assert form.fields["delete_profile"].required is False


def test_U358_BB_02():
    form = RemoveSpeakerForm(can_delete_profile=None, data={"delete_profile": "on"})
    assert "delete_profile" not in form.fields
    assert form.is_valid() is True
    assert "delete_profile" not in form.cleaned_data
