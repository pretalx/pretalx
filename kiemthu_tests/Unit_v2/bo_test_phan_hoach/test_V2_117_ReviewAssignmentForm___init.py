"""V2-117 (ReviewAssignmentForm.__init__) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: reviewers, đội reviewer của event, review_mapping, submissions, event (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U166 (ReviewAssignmentForm.__init__) — Bộ test Phân hoạch
import pytest
from django import forms
from django.core.files.uploadedfile import SimpleUploadedFile
from pretalx.orga.forms.review import ReviewAssignImportForm, ReviewAssignmentForm
from pretalx.person.models import User
from tests.factories import SubmissionFactory, TrackFactory, UserFactory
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


def _clean(content):
    form = ReviewAssignImportForm(event=None)
    form.cleaned_data = {"import_file": SimpleUploadedFile("a.json", content)}
    return form.clean_import_file()


@pytest.mark.django_db
def test_U166_BB_01(event, make_reviewer):
    t1, t2 = TrackFactory(event=event), TrackFactory(event=event)
    u2 = make_reviewer(tracks=[t1, t2], user=UserFactory(name="Bob"))
    u1 = UserFactory(name="Alice")
    event.teams.get(is_reviewer=True).members.add(u1)
    for title in ("Zeta", "Alpha", "Beta"):
        SubmissionFactory(event=event, title=title)
    form = ReviewAssignmentForm(event=event, review_mapping={"u1": ["S1"]})
    assert form.review_mapping == {"u1": ["S1"]}
    assert list(form.reviewers) == [u1, u2]
    assert [s.title for s in form.submissions] == ["Alpha", "Beta", "Zeta"]
    assert form.reviewers_by_track[t1] == {u1, u2}
    assert form.reviewers_by_track[t2] == {u1, u2}
    assert None not in form.reviewers_by_track


@pytest.mark.django_db
def test_U166_BB_02(event, make_reviewer):
    u3 = make_reviewer()
    SubmissionFactory(event=event, title="Beta")
    SubmissionFactory(event=event, title="Other")
    form = ReviewAssignmentForm(
        event=event,
        review_mapping=None,
        reviewers=User.objects.filter(pk=u3.pk),
        submissions=event.submissions.filter(title="Beta"),
    )
    assert form.review_mapping == {}
    assert list(form.reviewers) == [u3]
    assert [s.title for s in form.submissions] == ["Beta"]
    assert form.reviewers_by_track[None] == {u3}


@pytest.mark.django_db
def test_U166_BB_03(event):
    form = ReviewAssignmentForm(event=event)
    assert len(form.reviewers_by_track) == 0


@pytest.mark.django_db
@pytest.mark.xfail(
    reason="NGHI LỖI: event=None không được kiểm tra, ném AttributeError thay vì lỗi rõ ràng",
    strict=True,
)
def test_U166_BB_04():
    with pytest.raises((ValueError, TypeError)):
        ReviewAssignmentForm(
            event=None, reviewers=User.objects.all(), submissions=User.objects.none()
        )
