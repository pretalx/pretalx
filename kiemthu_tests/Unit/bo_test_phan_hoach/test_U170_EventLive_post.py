# U170 (EventLive.post) — Bộ test Phân hoạch
import pytest
from django.http import QueryDict
from pretalx.orga.views.event import EventLive, EventReviewSettings
from pretalx.submission.models import ReviewScoreCategory
from tests.factories import EventFactory, ReviewScoreCategoryFactory
from tests.utils import make_orga_user, make_request, make_view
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


PATCH = "pretalx.orga.views.event."

def _live(event, mocker, action="activate", result=([], [])):
    msgs = mocker.patch(PATCH + "messages")
    act = mocker.patch(PATCH + "activate_event", return_value=result)
    deact = mocker.patch(PATCH + "deactivate_event")
    user = make_orga_user(event, can_change_event_settings=True)
    request = make_request(event, user=user, method="post")
    request.POST = QueryDict(mutable=True)
    if action is not None:
        request.POST["action"] = action
    response = make_view(EventLive, request).post(request)
    success = [c.args[1] for c in msgs.success.call_args_list]
    return response, msgs, act, deact, success

def _scores_formset(event, method="get", data=None):
    request = make_request(event, user=make_orga_user(event), method=method)
    if data is not None:
        request.POST = data
    return make_view(EventReviewSettings, request).scores_formset, request

def _set_categories(event, n):
    ReviewScoreCategory.objects.filter(event=event).delete()
    return [ReviewScoreCategoryFactory(event=event) for __ in range(n)]


@pytest.mark.django_db
@pytest.mark.parametrize('extra', [['m1']], ids=['U170-BB-01'])
def test_event_live_activate(mocker, extra):
    event = EventFactory(is_public=False)
    response, msgs, act, __, success = _live(event, mocker, result=([], extra))
    act.assert_called_once()
    assert [str(s) for s in success] == ["This event is now public.", *extra]
    assert response.status_code == 302
    assert response.url == event.orga_urls.base


@pytest.mark.django_db
def test_U170_BB_02(mocker):
    event = EventFactory(is_public=False)
    response, msgs, __, __, success = _live(event, mocker, result=(["Missing **room**"], []))
    assert "<strong>room</strong>" in str(msgs.error.call_args.args[1])
    assert success == []
    event.refresh_from_db()
    assert event.is_public is False
    assert response.url == event.orga_urls.base


@pytest.mark.django_db
def test_U170_BB_03(mocker):
    event = EventFactory(is_public=True)
    response, __, __, deact, success = _live(event, mocker, action="deactivate")
    assert deact.call_args.args[0] == event
    assert [str(s) for s in success] == ["This event is now hidden."]
    assert response.status_code == 302


@pytest.mark.django_db
@pytest.mark.xfail(reason="NGHI LỖI: thiếu action vẫn ẩn sự kiện", strict=True)
def test_U170_BB_04(mocker):
    event = EventFactory(is_public=True)
    __, __, __, deact, success = _live(event, mocker, action=None)
    deact.assert_not_called()
    assert success == []
