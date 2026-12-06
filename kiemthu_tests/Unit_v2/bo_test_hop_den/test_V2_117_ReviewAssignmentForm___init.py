"""V2-117 (ReviewAssignmentForm.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): reviewers, đội reviewer của event
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): review_mapping, submissions, event
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest
from django import forms
from django.core.files.uploadedfile import SimpleUploadedFile
from pretalx.orga.forms.review import ReviewAssignImportForm, ReviewAssignmentForm
from pretalx.person.models import User
from tests.factories import SubmissionFactory, TrackFactory, UserFactory
from tests.factories import EventFactory, TeamFactory, UserFactory
from tests.utils import make_orga_user

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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

@pytest.mark.django_db
def test_U166_BB_08(event, make_reviewer):
    u1 = make_reviewer(user=UserFactory(name="Alice"))
    u2 = make_reviewer(user=UserFactory(name="Bob"))
    make_reviewer(user=UserFactory(name="Charlie"))
    qs = User.objects.filter(pk__in=[u1.pk, u2.pk]).order_by("name")
    form = ReviewAssignmentForm(event=event, reviewers=qs)
    assert list(form.reviewers) == [u1, u2]

@pytest.mark.django_db
def test_U166_BB_09(event):
    form = ReviewAssignmentForm(event=event)
    assert len(form.reviewers_by_track) == 0

@pytest.mark.django_db
def test_U166_BB_10(event, make_reviewer):
    t1 = TrackFactory(event=event)
    u1 = make_reviewer(tracks=[t1])
    form = ReviewAssignmentForm(event=event)
    assert form.reviewers_by_track[t1] == {u1}
