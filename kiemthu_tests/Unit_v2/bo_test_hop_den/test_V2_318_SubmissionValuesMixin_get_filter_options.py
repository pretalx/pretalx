"""V2-318 (SubmissionValuesMixin.get_filter_options) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): user, quyền xem speaker
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from decimal import Decimal

import pytest

from pretalx.orga.tables.submission import ReviewTable, SubmissionTable

from pretalx.person.models import User

from pretalx.submission.enums import SubmissionStates

from tests.factories import (
    ReviewFactory,
    ReviewScoreCategoryFactory,
    ReviewScoreFactory,
    SubmissionFactory,
    TagFactory,
    TrackFactory,
    UserFactory,
)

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

MOD = "pretalx.orga.tables.submission"

def mock_perms(mocker, user, perms):
    return mocker.patch.object(
        user, "has_perm", side_effect=lambda perm, obj=None: perms.get(perm, False)
    )

def flat_table(event, **kwargs):
    kwargs.setdefault("can_see_all_reviews", True)
    for key in ("is_reviewer", "can_view_speakers", "can_accept_submissions"):
        kwargs.setdefault(key, False)
    kwargs.setdefault("independent_categories", [])
    data = kwargs.pop("data", event.submissions.all())
    return ReviewTable(data, event=event, user=kwargs.pop("user", None), **kwargs)

def add_review(sub, values, user=None):
    review = ReviewFactory(submission=sub, **({"user": user} if user else {}))
    for cat, value in values.items():
        review.scores.add(ReviewScoreFactory(category=cat, value=value))
    return review

def score_table(event, sub, cats, **kwargs):
    return flat_table(
        event, data=event.submissions.filter(pk=sub.pk), independent_categories=cats, **kwargs
    )

@pytest.fixture
def s1(event):
    return SubmissionFactory(event=event)

@pytest.fixture
def c1(event):
    return ReviewScoreCategoryFactory(event=event, is_independent=True)

@pytest.mark.django_db
def test_U246_BB_01(event, make_reviewer):
    phase = event.active_review_phase
    phase.can_see_speaker_names = True
    phase.save()
    track = TrackFactory(event=event, name="Track1")
    user = make_reviewer(tracks=[track])
    options = SubmissionTable.get_filter_options(event, user)
    assert options["limit_tracks"] == user.get_reviewer_tracks(event)
    assert track.pk in options["limit_tracks"]
    assert options["can_view_speakers"] is True
    for key in SubmissionTable.filter_options:
        assert key in options

@pytest.mark.django_db
def test_U246_BB_02(event, make_reviewer, mocker):
    user = make_reviewer(can_change_submissions=True)
    mock_perms(mocker, user, {})
    options = SubmissionTable.get_filter_options(event, user)
    assert "limit_tracks" not in options
    assert options["can_view_speakers"] is False

@pytest.mark.django_db
def test_U246_BB_03(event):
    options = SubmissionTable.get_filter_options(event, None)
    assert options["can_view_speakers"] is False
    assert "limit_tracks" not in options

@pytest.mark.django_db
def test_U246_BB_04(event, mocker):
    user = User()
    has_perm = mocker.patch.object(user, "has_perm")
    options = SubmissionTable.get_filter_options(event, user)
    assert options["can_view_speakers"] is False
    assert "limit_tracks" not in options
    has_perm.assert_not_called()
