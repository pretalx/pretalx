import pytest
from django import forms
from django.core.files.uploadedfile import SimpleUploadedFile

from pretalx.orga.forms.review import ReviewAssignImportForm, ReviewAssignmentForm
from pretalx.person.models import User
from tests.factories import SubmissionFactory, TrackFactory, UserFactory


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


def _clean(content):
    form = ReviewAssignImportForm(event=None)
    form.cleaned_data = {"import_file": SimpleUploadedFile("a.json", content)}
    return form.clean_import_file()


@pytest.mark.parametrize(
    "content, expected",
    [(b'{"alice@x.org": ["ABCDE"]}', {"alice@x.org": ["ABCDE"]}), (b"{}", {})],
    ids=["U357-BB-01", "U357-BB-05"],
)
def test_clean_import_file_valid(content, expected):
    assert _clean(content) == expected


@pytest.mark.parametrize(
    "content",
    [b"", b'{"a": [1,', b"\xc3\x28", b"{"],
    ids=["U357-BB-02", "U357-BB-03", "U357-BB-04", "U357-BB-06"],
)
def test_clean_import_file_invalid(content):
    with pytest.raises(forms.ValidationError, match="Cannot parse JSON file."):
        _clean(content)
