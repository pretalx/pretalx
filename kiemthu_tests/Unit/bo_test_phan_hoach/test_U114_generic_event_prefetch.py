# U114 (generic_event_prefetch) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from django.apps import apps
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.prefetch import GenericPrefetch
from pretalx.common.domain.queries.log import generic_event_prefetch
from pretalx.person.models import ProfilePicture
from pretalx.schedule.models import Room
from pretalx.submission.models import AnswerOption, Resource, Review


@pytest.mark.django_db
def test_U114_BB_01():
    prefetch = generic_event_prefetch()
    assert isinstance(prefetch, GenericPrefetch)
    assert prefetch.prefetch_to == "content_object"
    qs = next(q for q in prefetch.querysets if q.model is Room)
    assert qs.query.select_related == {"event": {"cfp": {}}}


@pytest.mark.django_db
def test_U114_BB_02():
    prefetch = generic_event_prefetch()
    qs = next(q for q in prefetch.querysets if q.model is Resource)
    assert qs.query.select_related == {"submission": {"event": {"cfp": {}}}}


@pytest.mark.django_db
def test_U114_BB_03():
    prefetch = generic_event_prefetch()
    qs = next(q for q in prefetch.querysets if q.model is AnswerOption)
    assert qs.query.select_related == {"question": {"event": {"cfp": {}}}}


@pytest.mark.django_db
def test_U114_BB_04():
    prefetch = generic_event_prefetch()
    qs = next(q for q in prefetch.querysets if q.model is Review)
    assert qs.query.select_related == {"submission": {"event": {"cfp": {}}}, "user": {}}
    assert list(qs.query.select_related.keys()) == ["submission", "user"]


@pytest.mark.django_db
def test_U114_BB_05():
    prefetch = generic_event_prefetch()
    models = {q.model for q in prefetch.querysets}
    assert ProfilePicture not in models


@pytest.mark.django_db
def test_U114_BB_06(mocker):
    fake_field = SimpleNamespace(name="event", is_relation=True, related_model=Room)
    fake_model = SimpleNamespace(_meta=SimpleNamespace(fields=[fake_field]))
    mocker.patch.object(apps, "get_models", return_value=[fake_model, Room])
    spy_ct = mocker.spy(ContentType.objects, "get_for_models")
    prefetch = generic_event_prefetch()
    models = [q.model for q in prefetch.querysets]
    assert models == [Room]
    spy_ct.assert_called_once_with(Room)
