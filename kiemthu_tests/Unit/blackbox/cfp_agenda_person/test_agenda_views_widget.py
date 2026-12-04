import json

import pytest
from django.http import Http404

from pretalx.agenda.views.widget import version_prefix, widget_data
from pretalx.schedule.domain.release import freeze_schedule
from tests.factories import EventFactory
from tests.utils import make_orga_user, make_request


def _release(event, name):
    wip = event.schedules.get(version__isnull=True)
    schedule, _ = freeze_schedule(wip, name=name, notify_speakers=False)
    for attr in ("wip_schedule", "current_schedule"):
        event.__dict__.pop(attr, None)
    return schedule


@pytest.mark.django_db
def test_U257_BB_01():
    event = EventFactory()
    _release(event, "v1")
    request = make_request(event)
    assert version_prefix(request, event, version=None) == "v1"


@pytest.mark.django_db
def test_U257_BB_02():
    event = EventFactory()
    request = make_request(event)
    assert version_prefix(request, event, version="v0") == "v0"


@pytest.mark.django_db
def test_U085_BB_01():
    event = EventFactory()
    request = make_request(event, method="options")
    resp = widget_data(request, event.slug)
    assert resp.status_code == 200
    assert json.loads(resp.content) == {}
    assert resp["Access-Control-Allow-Origin"] == "*"
    assert resp["Access-Control-Allow-Headers"] == "authorization,content-type"


@pytest.mark.django_db
def test_U085_BB_02(mocker):
    event = EventFactory(is_public=True)
    event.feature_flags["show_schedule"] = True
    event.save()
    v1 = _release(event, "v1")
    mock_build = mocker.patch("pretalx.agenda.views.widget.build_widget_data", return_value={"ok": 1})
    request = make_request(event)
    resp = widget_data(request, event.slug)
    assert resp.status_code == 200
    assert json.loads(resp.content) == {"ok": 1}
    assert resp["Access-Control-Allow-Origin"] == "*"
    mock_build.assert_called_once_with(v1, all_talks=False)


@pytest.mark.django_db
def test_U085_BB_03(mocker):
    event = EventFactory(is_public=True)
    event.feature_flags["show_schedule"] = True
    event.save()
    _release(event, "v1")
    user = make_orga_user(event)
    mock_build = mocker.patch("pretalx.agenda.views.widget.build_widget_data", return_value={"wip": 1})
    request = make_request(event, user=user, path="/widget/schedule.json?v=wip")
    resp = widget_data(request, event.slug)
    assert resp.status_code == 200
    assert json.loads(resp.content) == {"wip": 1}
    mock_build.assert_called_once_with(event.wip_schedule, all_talks=True)


@pytest.mark.django_db
def test_U085_BB_04(mocker):
    event = EventFactory(is_public=True)
    event.feature_flags["show_schedule"] = True
    event.save()
    v1 = _release(event, "v1")
    _release(event, "v2")
    mock_build = mocker.patch("pretalx.agenda.views.widget.build_widget_data", return_value={"v": "v1"})
    request = make_request(event, path="/widget/schedule.json?v=V1")
    resp = widget_data(request, event.slug)
    assert resp.status_code == 200
    mock_build.assert_called_once_with(v1, all_talks=False)


@pytest.mark.django_db
def test_U085_BB_05(mocker):
    event = EventFactory(is_public=True)
    event.feature_flags["show_schedule"] = True
    event.save()
    _release(event, "v1")
    v2 = _release(event, "v2")
    mock_build = mocker.patch("pretalx.agenda.views.widget.build_widget_data", return_value={"v": "v2"})
    request = make_request(event, path="/widget/schedule.json?v=zzz")
    resp = widget_data(request, event.slug)
    assert resp.status_code == 200
    mock_build.assert_called_once_with(v2, all_talks=False)


@pytest.mark.django_db
def test_U085_BB_06():
    event = EventFactory(is_public=False)
    request = make_request(event)
    with pytest.raises(Http404):
        widget_data(request, event.slug)


@pytest.mark.django_db
def test_U085_BB_07():
    event = EventFactory(is_public=True)
    event.feature_flags["show_schedule"] = True
    event.save()
    _release(event, "v1")
    request = make_request(event, path="/widget/schedule.json?v=wip")
    with pytest.raises(Http404):
        widget_data(request, event.slug)


@pytest.mark.django_db
def test_U085_BB_08():
    event = EventFactory(is_public=True)
    event.feature_flags["show_widget_if_not_public"] = True
    event.save()
    request = make_request(event)
    with pytest.raises(Http404):
        widget_data(request, event.slug)
