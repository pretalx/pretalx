"""V2-013 (TalkSlotViewSet.get_queryset) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.event, self.is_orga, self.action, Input [self] → expand, query param filter (submission/schedule/schedule_version/speaker/room...), event.current_schedule
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from django.test import RequestFactory
from rest_framework.request import Request

from pretalx.api.views import schedule as schedule_views
from pretalx.api.views.schedule import TalkSlotViewSet


_RF = RequestFactory()


class _FakeQuerySet:
    def __init__(self, items=()):
        self._items = list(items)
        self._prefetch_related_lookups = []
        self.query = SimpleNamespace(select_related={})

    def _clone(self, items=None):
        clone = _FakeQuerySet(self._items if items is None else items)
        clone._prefetch_related_lookups = list(self._prefetch_related_lookups)
        clone.query = SimpleNamespace(
            select_related={
                k: (dict(v) if isinstance(v, dict) else v)
                for k, v in self.query.select_related.items()
            }
        )
        return clone

    def all(self):
        return self._clone()

    def only(self, *fields):
        return self._clone()

    def filter(self, **kwargs):
        items = list(self._items)
        if "schedule__event" in kwargs:
            ev = kwargs["schedule__event"]
            items = [item for item in items if item.schedule.event is ev]
        if "schedule" in kwargs:
            sched = kwargs["schedule"]
            items = [item for item in items if item.schedule is sched]
        return self._clone(items)

    def select_related(self, *fields):
        clone = self._clone()
        for field in fields:
            if "__" in field:
                parent, child = field.split("__", 1)
                existing = clone.query.select_related.setdefault(parent, {})
                if isinstance(existing, dict):
                    existing[child] = {}
            else:
                clone.query.select_related.setdefault(field, {})
        return clone

    def prefetch_related(self, *fields):
        clone = self._clone()
        clone._prefetch_related_lookups.extend(fields)
        return clone

    def count(self):
        return len(self._items)

    def __iter__(self):
        return iter(self._items)

    def __len__(self):
        return len(self._items)


def _setup_talk_slot_view(
    monkeypatch,
    *,
    event=None,
    is_orga=False,
    action="list",
    path="/",
    all_slots=(),
    public_slots=(),
):
    orga_qs = _FakeQuerySet(all_slots)
    public_qs = _FakeQuerySet(public_slots)
    submission_qs = _FakeQuerySet()

    monkeypatch.setattr(schedule_views, "TalkSlot", SimpleNamespace(objects=orga_qs))
    monkeypatch.setattr(schedule_views, "public_talk_slots", lambda ev: public_qs)
    monkeypatch.setattr(schedule_views, "Submission", SimpleNamespace(objects=submission_qs))
    monkeypatch.setattr(
        schedule_views,
        "Prefetch",
        lambda lookup, queryset=None: SimpleNamespace(prefetch_to=lookup, queryset=queryset),
    )
    monkeypatch.setattr(
        schedule_views,
        "sorted_speakers_prefetch",
        lambda prefix="": f"{prefix}speakers",
    )

    django_request = _RF.get(path)
    django_request.event = event
    django_request.user = SimpleNamespace(
        has_perm=lambda perm, obj=None: is_orga
    )
    drf_request = Request(django_request)
    drf_request.event = event
    drf_request.user = django_request.user

    view = TalkSlotViewSet()
    view.request = drf_request
    view.action = action
    view.kwargs = {}
    view.format_kwarg = None
    view.filterset_class = SimpleNamespace(
        get_fields=lambda: {"schedule": None, "room": None, "submission": None}
    )
    return view


def test_V2_013_BB_01(monkeypatch):
    event = SimpleNamespace(slug="ev", current_schedule=None)
    v1 = SimpleNamespace(pk=1, event=event, version="v1")
    wip = SimpleNamespace(pk=2, event=event, version=None)
    event.current_schedule = v1
    s_v1 = SimpleNamespace(pk=10, schedule=v1, is_visible=True)
    s_wip = SimpleNamespace(pk=11, schedule=wip, is_visible=True)

    view = _setup_talk_slot_view(
        monkeypatch, event=event, is_orga=True, action="list", all_slots=[s_v1, s_wip]
    )
    qs = view.get_queryset()
    assert list(qs) == [s_v1]


def test_V2_013_BB_02(monkeypatch):
    event = SimpleNamespace(slug="ev", current_schedule=None)
    v1 = SimpleNamespace(pk=1, event=event, version="v1")
    event.current_schedule = v1
    s_pub = SimpleNamespace(pk=10, schedule=v1, is_visible=True)

    view = _setup_talk_slot_view(
        monkeypatch,
        event=event,
        is_orga=False,
        action="list",
        path="/?expand= submission",
        public_slots=[s_pub],
    )
    qs = view.get_queryset()
    assert list(qs) == [s_pub]
    lookups = [getattr(p, "prefetch_to", p) for p in qs._prefetch_related_lookups]
    assert "submission__tags" in lookups
    assert "submission__resources" in lookups


def test_V2_013_BB_03(monkeypatch):
    event = SimpleNamespace(slug="ev", current_schedule=None)
    wip = SimpleNamespace(pk=2, event=event, version=None)
    s_wip = SimpleNamespace(pk=11, schedule=wip, is_visible=True)

    view = _setup_talk_slot_view(
        monkeypatch,
        event=event,
        is_orga=True,
        action="list",
        path="/?expand=submissions",
        all_slots=[s_wip],
    )
    qs = view.get_queryset()
    assert qs.count() == 0
    lookups = [getattr(p, "prefetch_to", p) for p in qs._prefetch_related_lookups]
    assert "submission__tags" not in lookups


def test_V2_013_BB_04(monkeypatch):
    event = SimpleNamespace(slug="ev", current_schedule=None)
    v1 = SimpleNamespace(pk=1, event=event, version="v1")
    wip = SimpleNamespace(pk=2, event=event, version=None)
    event.current_schedule = v1
    s_wip = SimpleNamespace(pk=11, schedule=wip, is_visible=True)

    view = _setup_talk_slot_view(
        monkeypatch,
        event=event,
        is_orga=True,
        action="list",
        path=f"/?schedule={wip.pk}&expand=submission.track",
        all_slots=[s_wip],
    )
    qs = view.get_queryset()
    assert s_wip in qs
    lookups = [getattr(p, "prefetch_to", p) for p in qs._prefetch_related_lookups]
    assert "submission__track" in lookups


def test_V2_013_BB_05(monkeypatch):
    event = SimpleNamespace(slug="ev", current_schedule=None)
    v0 = SimpleNamespace(pk=1, event=event, version="v0")
    v1 = SimpleNamespace(pk=2, event=event, version="v1")
    event.current_schedule = v1
    s_v0 = SimpleNamespace(pk=10, schedule=v0, is_visible=True)

    view = _setup_talk_slot_view(
        monkeypatch,
        event=event,
        is_orga=True,
        action="retrieve",
        path="/?expand=submission.submission_type",
        all_slots=[s_v0],
    )
    qs = view.get_queryset()
    assert s_v0 in qs
    assert "submission_type" in qs.query.select_related["submission"]


def test_V2_013_BB_06(monkeypatch):
    view = _setup_talk_slot_view(monkeypatch, event=None)
    assert view.get_queryset() is TalkSlotViewSet.queryset
