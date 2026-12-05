# U357 (ReviewAssignImportForm.clean_import_file) — Bộ test Biên & Cận biên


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


@pytest.mark.parametrize('content, expected', [(b'{}', {})], ids=['U357-BB-05'])
def test_clean_import_file_valid(content, expected):
    assert _clean(content) == expected


@pytest.mark.parametrize('content', [b'{'], ids=['U357-BB-06'])
def test_clean_import_file_invalid(content):
    with pytest.raises(forms.ValidationError, match="Cannot parse JSON file."):
        _clean(content)
