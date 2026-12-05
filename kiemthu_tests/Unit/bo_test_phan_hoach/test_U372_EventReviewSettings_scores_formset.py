# U372 (EventReviewSettings.scores_formset) — Bộ test Phân hoạch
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
def test_U372_BB_01():
    event = EventFactory()
    _set_categories(event, 2)
    formset, __ = _scores_formset(event)
    assert formset.is_bound is False
    assert formset.prefix == "scores"
    assert len(formset.forms) == 2
    assert formset.can_delete is True


@pytest.mark.django_db
def test_U372_BB_02():
    event, other = EventFactory(), EventFactory()
    (c1,) = _set_categories(event, 1)
    (c9,) = _set_categories(other, 1)
    data = QueryDict("scores-TOTAL_FORMS=1&scores-INITIAL_FORMS=1")
    formset, request = _scores_formset(event, method="post", data=data)
    assert formset.is_bound is True
    assert formset.data is request.POST
    assert c1 in formset.queryset and c9 not in formset.queryset
