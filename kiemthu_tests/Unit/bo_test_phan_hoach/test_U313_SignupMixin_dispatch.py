# U313 (SignupMixin.dispatch) — Bộ test Phân hoạch
from urllib.parse import unquote
import pytest
from django.http import HttpResponse
from pretalx.agenda.views.talk import SignupMixin
from pretalx.schedule.domain.release import freeze_schedule
from tests.factories import EventFactory, SubmissionFactory, TalkSlotFactory, UserFactory
from tests.utils import make_request, make_view


@pytest.mark.django_db
def test_U313_BB_01(mocker):
    event = EventFactory(is_public=True)
    event.feature_flags["show_schedule"] = True
    event.save()
    sub = SubmissionFactory(event=event, code="ABC", state="confirmed")
    TalkSlotFactory(submission=sub, schedule=event.wip_schedule, is_visible=True)
    freeze_schedule(event.wip_schedule, name="v1")
    user = UserFactory()
    request = make_request(event, user=user)
    view = make_view(SignupMixin, request, slug="ABC")
    mocker.patch("pretalx.common.views.mixins.PermissionRequired.dispatch", return_value=HttpResponse("ok"))
    resp = view.dispatch(request, slug="ABC")
    assert resp.status_code == 200
    assert resp.content == b"ok"


@pytest.mark.django_db
def test_U313_BB_02():
    event = EventFactory(is_public=True)
    event.feature_flags["show_schedule"] = True
    event.save()
    sub = SubmissionFactory(event=event, code="ABC", state="confirmed")
    TalkSlotFactory(submission=sub, schedule=event.wip_schedule, is_visible=True)
    freeze_schedule(event.wip_schedule, name="v1")
    request = make_request(event)
    view = make_view(SignupMixin, request, slug="ABC")
    resp = view.dispatch(request, slug="ABC")
    assert resp.status_code == 302
    location = unquote(resp["Location"])
    assert location.startswith(str(event.urls.login))
    assert f"next={sub.urls.public}#signup" in location
