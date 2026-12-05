"""V2-315 (SpeakerTable.render_speaker_type) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: record.is_managed (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U366 (SpeakerTable.render_speaker_type) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.orga.tables.speaker import SpeakerInformationTable, SpeakerTable
from tests.factories import EventFactory, SpeakerFactory, TrackFactory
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
@pytest.mark.parametrize(
    "managed, expected",
    [(True, "Managed"), (False, "Self-managed")],
    ids=["U366-BB-01", "U366-BB-02"],
)
def test_render_speaker_type(event, orga_user, managed, expected):
    profile = SpeakerFactory(event=event, **({"user": None} if managed else {}))
    table = SpeakerTable([], event=event, user=orga_user)
    assert str(table.render_speaker_type(profile)) == expected
