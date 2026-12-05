# U368 (RecoverView.dispatch) — Bộ test Biên & Cận biên


import datetime as dt


from urllib.parse import quote


import pytest


from django.contrib.auth.models import AnonymousUser


from django.urls import reverse


from django.utils.timezone import now


from freezegun import freeze_time


from pretalx.common.text.phrases import phrases


from pretalx.orga.views.auth import RecoverView, VerifyView


from tests.factories import UserFactory


from tests.utils import make_request, make_view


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


MOD = "pretalx.orga.views.auth"


def dispatch(event, token):
    request = make_request(event)
    view = make_view(RecoverView, request, token=token)
    view.user = None
    view.args = ()
    return view, view.dispatch(request, token=token)


def make_user(delta):
    return UserFactory(pw_reset_token="abc", pw_reset_time=now() - delta)


@pytest.mark.django_db
@freeze_time("2026-12-01 12:00:00")
@pytest.mark.parametrize('delta', [dt.timedelta(days=1), dt.timedelta(days=1) - dt.timedelta(seconds=1)], ids=['U368-BB-04', 'U368-BB-05'])
def test_recover_valid(event, delta):
    u = make_user(delta)
    view, response = dispatch(event, "abc")
    assert view.user == u
    assert response.status_code == 200


@pytest.mark.django_db
@freeze_time("2026-12-01 12:00:00")
@pytest.mark.parametrize('delta, token', [(dt.timedelta(days=1, seconds=1), 'abc')], ids=['U368-BB-06'])
def test_recover_invalid(event, mocker, delta, token):
    make_user(delta)
    messages = mocker.patch(f"{MOD}.messages")
    __, response = dispatch(event, token)
    assert messages.error.call_args.args[1] == phrases.cfp.auth_reset_fail
    assert response.status_code == 302
    assert response.url == reverse("orga:auth.reset")
