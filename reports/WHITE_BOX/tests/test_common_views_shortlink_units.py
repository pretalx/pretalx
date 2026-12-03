from types import SimpleNamespace

import pytest
from django.http import Http404
from django.test import RequestFactory

from pretalx.common.views import shortlink as shortlink_module
from pretalx.common.views.shortlink import shortlink_view

pytestmark = pytest.mark.unit


class _DoesNotExist(Exception):
    pass


def _patch_models(
    monkeypatch,
    *,
    submission=None,
    speakers=None,
    user=None,
):
    class _SubmissionQuery:
        def select_related(self, *args):
            return self

        def get(self, **kwargs):
            if submission is None:
                raise _DoesNotExist
            return submission

    class _FakeSubmission:
        DoesNotExist = _DoesNotExist
        objects = _SubmissionQuery()

    class _SpeakerQuery(list):
        def filter(self, **kwargs):
            return self

        def select_related(self, *args):
            return self

        def order_by(self, *args):
            return _SpeakerQuery(speakers or [])

    class _FakeSpeakerProfile:
        objects = _SpeakerQuery()

    class _UserManager:
        def get(self, **kwargs):
            if user is None:
                raise _DoesNotExist
            return user

    class _FakeUser:
        DoesNotExist = _DoesNotExist
        objects = _UserManager()

    monkeypatch.setattr(shortlink_module, "Submission", _FakeSubmission)
    monkeypatch.setattr(shortlink_module, "SpeakerProfile", _FakeSpeakerProfile)
    monkeypatch.setattr(shortlink_module, "User", _FakeUser)


def _make_request(allowed_perms=()):
    request = RequestFactory().get("/ABC/")
    request.user = SimpleNamespace(
        has_perm=lambda perm, obj=None: perm in allowed_perms
    )
    return request


@pytest.mark.parametrize(
    ("allowed_perms", "expected_url"),
    (
        (("submission.orga_list_submission",), "/orga/sub/"),
        (("submission.view_public_submission",), "/public/sub/"),
    ),
)
def test_shortlink_view_submission_redirects(monkeypatch, allowed_perms, expected_url):
    submission = SimpleNamespace(
        orga_urls=SimpleNamespace(base="/orga/sub/"),
        urls=SimpleNamespace(public="/public/sub/"),
    )
    _patch_models(monkeypatch, submission=submission)

    response = shortlink_view(_make_request(allowed_perms), "SUB1")

    assert response.status_code == 302
    assert response.url == expected_url


def test_shortlink_view_speaker_admin_redirect(monkeypatch):
    speaker_user = SimpleNamespace(orga_urls=SimpleNamespace(admin="/admin/u/"))
    speaker = SimpleNamespace(
        user=speaker_user,
        orga_urls=SimpleNamespace(base="/orga/sp/"),
        event=SimpleNamespace(urls=SimpleNamespace(user="/user/ev/")),
        urls=SimpleNamespace(public="/public/sp/"),
    )
    _patch_models(monkeypatch, speakers=[speaker])

    response = shortlink_view(
        _make_request(("person.administrator_user",)), "SPK1"
    )

    assert response.status_code == 302
    assert response.url == "/admin/u/"


def test_shortlink_view_speaker_orga_redirect(monkeypatch):
    speaker = SimpleNamespace(
        user=None,
        orga_urls=SimpleNamespace(base="/orga/sp/"),
        event=SimpleNamespace(urls=SimpleNamespace(user="/user/ev/")),
        urls=SimpleNamespace(public="/public/sp/"),
    )
    _patch_models(monkeypatch, speakers=[speaker])

    response = shortlink_view(
        _make_request(("person.orga_list_speakerprofile",)), "SPK1"
    )

    assert response.status_code == 302
    assert response.url == "/orga/sp/"


def test_shortlink_view_speaker_self_redirect(monkeypatch):
    request = _make_request()
    speaker = SimpleNamespace(
        user=request.user,
        orga_urls=SimpleNamespace(base="/orga/sp/"),
        event=SimpleNamespace(urls=SimpleNamespace(user="/user/ev/")),
        urls=SimpleNamespace(public="/public/sp/"),
    )
    _patch_models(monkeypatch, speakers=[speaker])

    response = shortlink_view(request, "SPK1")

    assert response.status_code == 302
    assert response.url == "/user/ev/"


def test_shortlink_view_speaker_public_redirect(monkeypatch):
    speaker = SimpleNamespace(
        user=SimpleNamespace(),
        orga_urls=SimpleNamespace(base="/orga/sp/"),
        event=SimpleNamespace(urls=SimpleNamespace(user="/user/ev/")),
        urls=SimpleNamespace(public="/public/sp/"),
    )
    _patch_models(monkeypatch, speakers=[speaker])

    response = shortlink_view(
        _make_request(("person.view_speakerprofile",)), "SPK1"
    )

    assert response.status_code == 302
    assert response.url == "/public/sp/"


def test_shortlink_view_user_admin_redirect(monkeypatch):
    user = SimpleNamespace(orga_urls=SimpleNamespace(admin="/admin/user/"))
    _patch_models(monkeypatch, user=user)

    response = shortlink_view(
        _make_request(("person.administrator_user",)), "USR1"
    )

    assert response.status_code == 302
    assert response.url == "/admin/user/"


def test_shortlink_view_raises_404_when_nothing_matches(monkeypatch):
    submission = SimpleNamespace(
        orga_urls=SimpleNamespace(base="/orga/sub/"),
        urls=SimpleNamespace(public="/public/sub/"),
    )
    speaker = SimpleNamespace(
        user=None,
        orga_urls=SimpleNamespace(base="/orga/sp/"),
        event=SimpleNamespace(urls=SimpleNamespace(user="/user/ev/")),
        urls=SimpleNamespace(public="/public/sp/"),
    )
    user = SimpleNamespace(orga_urls=SimpleNamespace(admin="/admin/user/"))
    _patch_models(monkeypatch, submission=submission, speakers=[speaker], user=user)

    with pytest.raises(Http404):
        shortlink_view(_make_request(), "NONE")


def test_shortlink_view_raises_404_when_user_missing(monkeypatch):
    _patch_models(monkeypatch)

    with pytest.raises(Http404):
        shortlink_view(_make_request(), "MISSING")
