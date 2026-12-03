from types import SimpleNamespace

import pytest
from rest_framework.exceptions import ValidationError

from pretalx.api.views import schedule as schedule_views

pytestmark = pytest.mark.unit


class _DummyQuery:
    def __init__(self):
        self.filter_kwargs = None
        self.only_args = None
        self.select_related_calls = []
        self.prefetch_related_calls = []

    def all(self):
        return self

    def only(self, *fields):
        self.only_args = fields
        return self

    def filter(self, **kwargs):
        self.filter_kwargs = kwargs
        return self

    def select_related(self, *fields):
        self.select_related_calls.append(fields)
        return self

    def prefetch_related(self, *fields):
        self.prefetch_related_calls.append(fields)
        return self


def test_schedule_release_creates_schedule(monkeypatch):
    wip_schedule = SimpleNamespace(pk=1)
    released_schedule = SimpleNamespace(pk=2)
    user = SimpleNamespace(pk=9)
    request = SimpleNamespace(
        event=SimpleNamespace(wip_schedule=wip_schedule),
        data={"version": "v2", "comment": "Final"},
        user=user,
    )
    serializer = SimpleNamespace(
        is_valid=lambda raise_exception=False: True,
        validated_data={"version": "v2", "comment": "Final"},
    )
    freeze_calls = []

    def fake_freeze(wip, *, name, user, notify_speakers, comment):
        freeze_calls.append((wip, name, user, notify_speakers, comment))
        return released_schedule, SimpleNamespace(pk=3)

    monkeypatch.setattr(schedule_views, "freeze_schedule", fake_freeze)
    monkeypatch.setattr(
        schedule_views,
        "ScheduleSerializer",
        lambda schedule, context=None: SimpleNamespace(
            data={"id": schedule.pk, "ctx": context}
        ),
    )

    view = schedule_views.ScheduleViewSet()
    monkeypatch.setattr(view, "get_serializer", lambda instance=None, data=None: serializer)
    monkeypatch.setattr(view, "get_serializer_context", lambda: {"event": "ev"})

    response = view.release(request, event="ev")

    assert response.status_code == 201
    assert response.data == {"id": 2, "ctx": {"event": "ev"}}
    assert freeze_calls == [(wip_schedule, "v2", user, False, "Final")]


def test_schedule_release_raises_validation_error_on_release_error(monkeypatch):
    request = SimpleNamespace(
        event=SimpleNamespace(wip_schedule=SimpleNamespace(pk=1)),
        data={"version": "v1"},
        user=SimpleNamespace(pk=9),
    )
    serializer = SimpleNamespace(
        is_valid=lambda raise_exception=False: True,
        validated_data={"version": "v1", "comment": None},
    )

    def fake_freeze(*args, **kwargs):
        raise schedule_views.ScheduleReleaseError("already released")

    monkeypatch.setattr(schedule_views, "freeze_schedule", fake_freeze)

    view = schedule_views.ScheduleViewSet()
    monkeypatch.setattr(view, "get_serializer", lambda instance=None, data=None: serializer)

    with pytest.raises(ValidationError) as exc_info:
        view.release(request, event="ev")

    assert "version" in exc_info.value.detail


def _make_talk_slot_view(
    monkeypatch,
    *,
    event=True,
    is_orga=False,
    action="list",
    expand="",
    query_params=None,
):
    orga_query = _DummyQuery()
    public_query = _DummyQuery()
    submission_query = _DummyQuery()
    sentinel_qs = SimpleNamespace(name="default-queryset")

    monkeypatch.setattr(schedule_views, "TalkSlot", SimpleNamespace(objects=orga_query))
    monkeypatch.setattr(schedule_views, "public_talk_slots", lambda ev: public_query)
    monkeypatch.setattr(
        schedule_views, "Submission", SimpleNamespace(objects=submission_query)
    )
    monkeypatch.setattr(
        schedule_views, "Prefetch", lambda lookup, queryset=None: ("Prefetch", lookup, queryset)
    )
    monkeypatch.setattr(
        schedule_views, "sorted_speakers_prefetch", lambda prefix="": f"speakers:{prefix}"
    )

    view = schedule_views.TalkSlotViewSet()
    view.queryset = sentinel_qs
    view.action = action
    current_schedule = SimpleNamespace(pk=10)
    event_obj = SimpleNamespace(current_schedule=current_schedule) if event else None
    monkeypatch.setattr(
        schedule_views.TalkSlotViewSet, "event", property(lambda self: event_obj)
    )
    monkeypatch.setattr(
        schedule_views.TalkSlotViewSet, "is_orga", property(lambda self: is_orga)
    )
    params = {"expand": expand} if expand else {}
    if query_params:
        params.update(query_params)
    view.request = SimpleNamespace(query_params=params)
    view.filterset_class = SimpleNamespace(get_fields=lambda: {"room": None})
    expanded_set = {f.strip() for f in expand.split(",") if f.strip()}
    monkeypatch.setattr(
        view,
        "check_expanded_fields",
        lambda *fields: [field for field in fields if field in expanded_set],
    )
    active_query = orga_query if is_orga else public_query
    return view, active_query, submission_query, current_schedule, sentinel_qs


def test_talk_slot_get_queryset_returns_default_without_event(monkeypatch):
    view, _, _, _, sentinel_qs = _make_talk_slot_view(monkeypatch, event=False)

    assert view.get_queryset() is sentinel_qs


def test_talk_slot_get_queryset_list_public_unexpanded_filters_current_schedule(
    monkeypatch,
):
    view, query, submission_query, current_schedule, _ = _make_talk_slot_view(
        monkeypatch, is_orga=False, action="list", expand=""
    )

    result = view.get_queryset()

    assert result is query
    assert submission_query.only_args == ("code", "duration", "submission_type", "event")
    assert query.filter_kwargs == {"schedule": current_schedule}


def test_talk_slot_get_queryset_list_orga_expanded_with_active_filter(monkeypatch):
    view, query, submission_query, _, _ = _make_talk_slot_view(
        monkeypatch,
        is_orga=True,
        action="list",
        expand="submission.track,submission.submission_type",
        query_params={"room": "1"},
    )

    result = view.get_queryset()

    assert result is query
    assert query.filter_kwargs == {"schedule__event": view.event}
    assert submission_query.select_related_calls == [
        ("event", "submission_type", "track")
    ]
    assert ("speakers:submission__", "submission__tags", "submission__resources") in query.prefetch_related_calls
    assert ("submission__track", "submission__submission_type") in query.prefetch_related_calls


def test_talk_slot_get_queryset_retrieve_expanded(monkeypatch):
    view, query, _, _, _ = _make_talk_slot_view(
        monkeypatch,
        is_orga=False,
        action="retrieve",
        expand="submission.track",
    )

    result = view.get_queryset()

    assert result is query
    assert (
        "submission",
        "submission__event",
        "submission__submission_type",
        "submission__track",
        "schedule__event",
    ) in query.select_related_calls
    assert ("submission__track",) in query.select_related_calls
    assert query.filter_kwargs is None
