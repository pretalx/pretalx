"""V2-312 (TrackTable.__init__) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: event.get_feature_flag('attendee_signup') (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U363 (TrackTable.__init__) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.orga.tables.cfp import SubmitterAccessCodeTable, TrackTable
from tests.factories import SubmissionTypeFactory, SubmitterAccessCodeFactory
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


@pytest.mark.django_db
def test_U363_BB_01(event, orga_user):
    event.feature_flags["attendee_signup"] = False
    TrackTable([], event=event, user=orga_user)
    event.feature_flags["attendee_signup"] = True
    table = TrackTable([], event=event, user=orga_user)
    assert isinstance(table.exclude, list)
    assert "attendee_signup_required" not in table.exclude
    assert "attendee_signup_required" not in (TrackTable._meta.exclude or ())


@pytest.mark.django_db
def test_U363_BB_02(event, orga_user):
    event.feature_flags["attendee_signup"] = False
    table = TrackTable([], event=event, user=orga_user)
    assert "attendee_signup_required" in table.exclude
