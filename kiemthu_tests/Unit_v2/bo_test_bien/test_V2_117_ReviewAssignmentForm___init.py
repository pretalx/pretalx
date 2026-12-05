"""V2-117 (ReviewAssignmentForm.__init__) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: reviewers, đội reviewer của event (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U166 (ReviewAssignmentForm.__init__) — Bộ test Biên & Cận biên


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
def test_U166_BB_05(event, make_reviewer):
    make_reviewer()
    make_reviewer()
    form = ReviewAssignmentForm(event=event, reviewers=User.objects.none())
    assert list(form.reviewers) == []


@pytest.mark.django_db
def test_U166_BB_06(event, make_reviewer):
    u1 = make_reviewer()
    make_reviewer()
    form = ReviewAssignmentForm(event=event, reviewers=User.objects.filter(pk=u1.pk))
    assert list(form.reviewers) == [u1]


@pytest.mark.django_db
def test_U166_BB_07(event, make_reviewer):
    t1 = TrackFactory(event=event)
    u1 = make_reviewer(tracks=[t1])
    u2 = make_reviewer(tracks=[t1])
    form = ReviewAssignmentForm(event=event)
    assert form.reviewers_by_track[t1] == {u1, u2}
