# U053 (EventDashboardView.get_attention_items) — Bộ test Phân hoạch
import datetime as dt
from unittest.mock import Mock
import pytest
from django_scopes import scope
from freezegun import freeze_time
from pretalx.orga.views.dashboard import EventDashboardView
from pretalx.schedule.domain.release import freeze_schedule
from pretalx.submission.models import SubmissionStates
from tests.factories import (
    EventFactory,
    SpeakerFactory,
    SubmissionFactory,
    TalkSlotFactory,
)
from tests.utils import make_orga_user, make_published_schedule, make_request, make_view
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


PATCH = "pretalx.orga.views.dashboard."

def _attention(mocker, *, public=True, cfp_open=False, blocker=None, missing=0,
               mail_perm=True, outbox=0, can_change=True, counts=(0, 0)):
    event = EventFactory(is_public=public)
    event.cfp.__dict__["is_open"] = cfp_open
    blocker_mock = mocker.patch(PATCH + "access_code_blocker", return_value=blocker)
    outbox_mock = mocker.patch(PATCH + "outbox_mails")
    outbox_mock.return_value.count.return_value = outbox
    user = Mock(has_perm=lambda perm, obj: mail_perm and perm == "mail.list_queuedmail")
    view = make_view(EventDashboardView, make_request(event, user=user))
    view.__dict__["reviews_missing"] = missing
    items = view.get_attention_items(can_change, {"pending": counts[0], "accepted": counts[1]})
    return event, items, blocker_mock, outbox_mock

FROM, TO = dt.date(2026, 6, 10), dt.date(2026, 6, 12)

def _event(public=True, date_to=TO):
    return EventFactory(is_public=public, date_from=FROM, date_to=date_to)

def _ctx(event, mocker, today="2026-06-01", plugin_tiles=()):
    mocker.patch.object(EventDashboardView, "get_plugin_tiles", return_value=list(plugin_tiles))
    user = make_orga_user(event, can_change_event_settings=True)
    view = make_view(EventDashboardView, make_request(event, user=user))
    with freeze_time(f"{today} 12:00:00"):
        return view.get_context_data()

def _tile(ctx, small):
    found = [t for t in ctx["tiles"] if str(t.get("small")) == small]
    return found[0] if found else None

def _no_date_tile(ctx):
    return not any(
        "event start" in str(t.get("small")) or "event end" in str(t.get("small")) for t in ctx["tiles"]
    )


@pytest.mark.django_db
def test_U053_BB_01(mocker):
    event, items, __, __ = _attention(
        mocker, public=False, cfp_open=True, blocker="track", missing=2, outbox=1, counts=(1, 1)
    )
    assert len(items) == 6
    assert items[0] == {"type": "live"}
    assert items[1]["url"] == event.cfp.urls.tracks
    assert str(items[1]["action"]) == "Tracks" and items[1]["warning"] is True
    assert [i["count"] for i in items[2:]] == [2, 1, 1, 1]
    assert items[2]["url"] == event.orga_urls.reviews
    assert items[5]["url"] == event.orga_urls.outbox


@pytest.mark.django_db
def test_U053_BB_02(mocker):
    event, items, __, __ = _attention(mocker, cfp_open=True, blocker="submission_type")
    assert len(items) == 1
    assert str(items[0]["text"]) == "Your CfP is open, but nobody can submit a proposal without an access code."
    assert items[0]["url"] == event.cfp.urls.types
    assert str(items[0]["action"]) == "Session types" and items[0]["warning"] is True


@pytest.mark.django_db
def test_U053_BB_03(mocker):
    __, items, __, outbox = _attention(mocker, cfp_open=True, blocker=None, mail_perm=False, outbox=5)
    assert items == []
    outbox.assert_not_called()


@pytest.mark.django_db
def test_U053_BB_04(mocker):
    __, items, blocker, __ = _attention(mocker, public=False, cfp_open=True, blocker="track", can_change=False)
    assert items == []
    blocker.assert_not_called()
