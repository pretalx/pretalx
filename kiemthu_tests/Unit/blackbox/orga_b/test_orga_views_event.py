import pytest
from django.http import QueryDict

from pretalx.orga.views.event import EventLive, EventReviewSettings
from pretalx.submission.models import ReviewScoreCategory
from tests.factories import EventFactory, ReviewScoreCategoryFactory
from tests.utils import make_orga_user, make_request, make_view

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


@pytest.mark.django_db
@pytest.mark.parametrize(
    "extra",
    [["m1"], [], ["m1", "m2"]],
    ids=["U170-BB-01", "U170-BB-05", "U170-BB-06"],
)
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


@pytest.mark.django_db
@pytest.mark.parametrize("n", [0, 1], ids=["U372-BB-03", "U372-BB-04"])
def test_scores_formset_count(n):
    event = EventFactory()
    _set_categories(event, n)
    formset, __ = _scores_formset(event)
    assert len(formset.forms) == n
