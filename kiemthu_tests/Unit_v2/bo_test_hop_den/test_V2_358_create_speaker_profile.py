"""V2-358 (create_speaker_profile) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): email, name, tổ hợp email/name, locale
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest

from freezegun import freeze_time

from pretalx.person.domain import profile as profile_domain

from pretalx.person.domain.profile import create_speaker_profile, merge_speaker_profiles

from pretalx.person.enums import SpeakerProfileOrigin

from pretalx.person.models import SpeakerProfile

from pretalx.submission.models import Answer, SpeakerRole

from tests.factories import (
    AnswerFactory,
    AvailabilityFactory,
    EventFactory,
    FeedbackFactory,
    ProfilePictureFactory,
    QueuedMailFactory,
    QuestionFactory,
    SpeakerFactory,
    SpeakerRoleFactory,
    SubmissionFactory,
    UserFactory,
)

def _log(obj, action):
    return obj.logged_actions().get(action_type=action)

def _speaker_q(event):
    return QuestionFactory(event=event, target="speaker")

def _answer(question, speaker):
    return AnswerFactory(question=question, speaker=speaker, submission=None)

@pytest.mark.django_db
def test_U191_BB_01():
    event, orga = EventFactory(), UserFactory()
    profile = create_speaker_profile(
        event, name="Ann", email="a@x.org", locale="de", log_user=orga
    )
    profile = SpeakerProfile.objects.get(pk=profile.pk)
    assert (profile.event_id, profile.name, profile.email, profile.locale) == (
        event.pk, "Ann", "a@x.org", "de",
    )
    assert profile.origin == SpeakerProfileOrigin.ORGA
    assert profile.user_id is None
    log = _log(profile, "pretalx.speaker.create")
    assert log.is_orga_action is True
    assert log.person == orga
    assert log.data == {"email": "a@x.org", "name": "Ann"}

@pytest.mark.django_db
@pytest.mark.parametrize(
    "kwargs, expected",
    [
        ({"email": "b@x.org", "name": "", "locale": ""}, (None, "b@x.org", None)),
        ({"name": "Bob", "email": "", "locale": "de"}, ("Bob", None, "de")),
    ],
    ids=["U191-BB-02", "U191-BB-03"],
)
def test_create_speaker_profile_partial(kwargs, expected):
    profile = create_speaker_profile(EventFactory(), **kwargs)
    profile.refresh_from_db()
    assert (profile.name, profile.email, profile.locale) == expected

@pytest.mark.django_db
def test_U191_BB_04():
    event = EventFactory()
    with pytest.raises(ValueError, match=r"create_speaker_profile\(\) requires an email or a name"):
        create_speaker_profile(event, name="", email=None)
    assert not SpeakerProfile.objects.filter(event=event).exists()
