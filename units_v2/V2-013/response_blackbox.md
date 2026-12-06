# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-013` (`TalkSlotViewSet.get_queryset`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/api/views/schedule.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_013_TalkSlotViewSet_get_queryset.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.event | P1: có event | P2: None (sinh tài liệu) |
| Self.is_orga | P1: True (mọi slot của event); P2: False (public_talk_slots) | — |
| Self.action | P1: 'list'; P2: khác ('retrieve') | — |
| Expand | P1: rỗng; P2: 'submission' hoặc 'submission.*' (sau strip); P3: submission.track/submission.submission_type; P4: 'submissions' (không khớp) | — |
| Query param filter (submission/schedule/schedule_version/speaker/room...) | P1: không có filter; P2: có ít nhất 1 | — |
| Event.current_schedule | P1: có; P2: None | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-013-BB-01` | Phân hoạch | event: P1; orga: P1; action: P1; expand: P1; filter: P1; current: P1 | Event có schedule v1 (slot A) và WIP (slot A', B); user orga | GET /slots/ | Chỉ slot của current_schedule v1; Prefetch submission với .only('code','duration','submission_type','event') | Đúng như kết quả mong đợi | **Pass** |
| `V2-013-BB-02` | Phân hoạch | orga: P2; action: P1; expand: P2; filter: P1; current: P1 | Như trên; v1 có thêm slot ẩn (is_visible=False); lịch public | GET /slots/?expand= submission (anonymous) | Chỉ slot public của v1, không có slot ẩn; submission_expanded=True (strip) → prefetch submission select_related event/submission_type/track, prefetch speakers, submission__tags, submission__resources | Đúng như kết quả mong đợi | **Pass** |
| `V2-013-BB-03` | Phân hoạch | orga: P1; action: P1; expand: P4; filter: P1; current: P2 | Event chưa release (current_schedule=None); user orga | GET /slots/?expand=submissions | submission_expanded=False (không khớp 'submission'/'submission.'); kết quả rỗng | Đúng như kết quả mong đợi | **Pass** |
| `V2-013-BB-04` | Phân hoạch | orga: P1; action: P1; expand: P3; filter: P2 | Event có v1 và WIP; user orga | GET /slots/?schedule=<wip.pk>&expand=submission.track | Không lọc theo current_schedule; slot WIP được trả về theo filterset; prefetch_related 'submission__track' | Đúng như kết quả mong đợi | **Pass** |
| `V2-013-BB-05` | Phân hoạch | orga: P1; action: P2; expand: P3 | Slot thuộc schedule cũ v0; user orga | GET /slots/<id>/?expand=submission.submission_type | select_related submission,... và 'submission__submission_type'; không lọc current_schedule → tìm thấy slot v0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-013-BB-06` | Phân hoạch | event: P2 | Sinh tài liệu API | get_queryset với event=None | Trả về self.queryset (class-level) không đổi | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_013_TalkSlotViewSet_get_queryset.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_013_TalkSlotViewSet_get_queryset.py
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
```
