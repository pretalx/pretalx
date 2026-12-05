"""V2-311 (can_view_speaker_names) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: đội reviewer của user trong event, Input [user, obj] → event.active_review_phase (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U213 (can_view_speaker_names) — Bộ test Phân hoạch
import pytest
from pretalx.orga.rules import can_view_speaker_names
from tests.factories import SubmissionFactory, UserFactory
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


def set_phase(event, active=True, can_see=True):
    if not active:
        event.review_phases.update(is_active=False)
        return
    phase = event.active_review_phase
    phase.can_see_speaker_names = can_see
    phase.save()


@pytest.mark.django_db
@pytest.mark.parametrize('hides, active, can_see, expected', [(None, True, False, False), ([True], True, True, False), ([False], False, True, False)], ids=['U213-BB-01', 'U213-BB-02', 'U213-BB-03'])
def test_can_view_speaker_names(event, make_reviewer, hides, active, can_see, expected):
    user = UserFactory()
    for hide in hides or []:
        make_reviewer(user=user, force_hide_speaker_names=hide)
    set_phase(event, active, can_see)
    sub = SubmissionFactory(event=event)
    assert can_view_speaker_names(user, sub) is expected
