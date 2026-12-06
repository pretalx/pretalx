"""V2-006 (WriteSessionMailForm.clean) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): cleaned_data['submissions'], cleaned_data['speakers'], event.current_schedule
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): has_filters, tổ hợp người nhận, managed_recipients, Input [self] → speaker.effective_email
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from itertools import count
from types import SimpleNamespace
from pretalx.mail.interfaces.forms import compose
from pretalx.mail.interfaces.forms.compose import WriteSessionMailForm
from pretalx.mail.models import MailTemplate

_PK_SEQ = count(1)


class _HashableNS(SimpleNamespace):
    __hash__ = object.__hash__
    __eq__ = object.__eq__


class _DummySubmissionQuery:
    def __init__(self, items=None):
        self._items = list(items or [])

    def order_by(self, *args):
        return self

    def select_related(self, *args):
        return self

    def with_sorted_speakers(self):
        return self

    def none(self):
        return _DummySubmissionQuery([])

    def filter(self, **kwargs):
        items = list(self._items)
        if "pk" in kwargs:
            items = [s for s in items if s.pk == kwargs["pk"]]
        if "pk__in" in kwargs:
            pks = set(kwargs["pk__in"])
            items = [s for s in items if s.pk in pks]
        if "code__in" in kwargs:
            codes = set(kwargs["code__in"])
            items = [s for s in items if s.code in codes]
        return _DummySubmissionQuery(items)

    def prefetch_related(self, prefetch_obj):
        if getattr(prefetch_obj, "to_attr", None) == "current_schedule_slots":
            slots = list(prefetch_obj.queryset._items)
            for sub in self._items:
                setattr(
                    sub,
                    "current_schedule_slots",
                    [slot for slot in slots if slot.submission is sub],
                )
        return self

    def __or__(self, other):
        seen = set()
        merged = []
        for sub in [*self._items, *other._items]:
            if sub.pk not in seen:
                seen.add(sub.pk)
                merged.append(sub)
        return _DummySubmissionQuery(merged)

    def __len__(self):
        return len(self._items)

    def __iter__(self):
        return iter(self._items)


class _DummyTalkQuery:
    def __init__(self, items=None):
        self._items = list(items or [])

    def filter(self, **kwargs):
        items = list(self._items)
        if "is_visible" in kwargs:
            items = [s for s in items if s.is_visible is kwargs["is_visible"]]
        return _DummyTalkQuery(items)

    def select_related(self, *args):
        return self

    def __len__(self):
        return len(self._items)

    def __iter__(self):
        return iter(self._items)


class _DummySpeakerQuery:
    def __init__(self, items=None):
        self._items = list(items or [])

    def order_by(self, *args):
        return self

    def filter(self, **kwargs):
        items = list(self._items)
        if "pk__in" in kwargs:
            wanted = {str(x) for x in kwargs["pk__in"]}
            items = [s for s in items if str(s.pk) in wanted]
        return _DummySpeakerQuery(items)

    def all(self):
        return self

    def none(self):
        return _DummySpeakerQuery([])

    def __len__(self):
        return len(self._items)

    def __iter__(self):
        return iter(self._items)


def _make_event():
    return SimpleNamespace(
        pk=next(_PK_SEQ),
        slug="conf",
        name="Conf",
        locales=["en"],
        locale="en",
        submissions=_DummySubmissionQuery(),
        questions=_DummySubmissionQuery(),
        current_schedule=None,
        _speakers=[],
    )


def _speaker(event, user=True, email=None):
    pk = next(_PK_SEQ)
    spk = _HashableNS(
        pk=pk,
        user_id=pk + 1000 if user else None,
        effective_email=email if email is not None else (f"u{pk}@x.org" if user else ""),
        get_display_name=lambda: f"Speaker {pk}",
    )
    event._speakers.append(spk)
    return spk


def _submission(event, speakers, code=None, title="Talk"):
    pk = next(_PK_SEQ)
    sub = _HashableNS(
        pk=pk,
        code=code or f"CODE{pk}",
        title=title,
        sorted_speakers=list(speakers),
        event=event,
    )
    event.submissions._items.append(sub)
    return sub


def _schedule(event):
    sched = SimpleNamespace(talks=_DummyTalkQuery())
    event.current_schedule = sched
    return sched


def _talk_slot(submission, schedule, *, is_visible=True):
    slot = _HashableNS(pk=next(_PK_SEQ), submission=submission, is_visible=is_visible)
    schedule.talks._items.append(slot)
    return slot


def _make_form(monkeypatch, event, data=None, **kwargs):
    monkeypatch.setattr(
        compose,
        "submitters_for_event",
        lambda ev, include_bare=True: _DummySpeakerQuery(ev._speakers),
    )
    monkeypatch.setattr(compose, "filter_reachable", lambda qs: qs)
    monkeypatch.setattr(compose, "get_available_placeholders", lambda event, kwargs: {})
    monkeypatch.setattr(MailTemplate, "clean", lambda self: None)
    monkeypatch.setattr(MailTemplate, "validate_unique", lambda self, exclude=None: None)
    tpl = MailTemplate(event_id=event.pk)
    tpl._state.fields_cache["event"] = event
    payload = {"subject_0": "Hi", "text_0": "Body", **(data or {})}
    return WriteSessionMailForm(
        data=payload,
        event=event,
        instance=tpl,
        **kwargs,
    )


# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def test_V2_006_BB_01(monkeypatch):
    ev = _make_event()
    s1, s2 = _speaker(ev, email="s1@x.org"), _speaker(ev, email="s2@x.org")
    a = _submission(ev, [s1, s2])
    form = _make_form(
        monkeypatch,
        ev,
        filtered_submissions=ev.submissions.filter(pk=a.pk),
        has_filters=True,
    )
    assert form.is_valid(), form.errors
    assert form._recipients == [
        {"submission": a, "speaker": s1},
        {"submission": a, "speaker": s2},
    ]
    assert form.unreachable_recipients == []


def test_V2_006_BB_02(monkeypatch):
    ev = _make_event()
    s3 = _speaker(ev, user=True, email="")
    b = _submission(ev, [s3], code="ABC")
    sched = _schedule(ev)
    x = _talk_slot(b, sched, is_visible=True)
    s4 = _speaker(ev, user=False, email="s4@x.org")
    form = _make_form(
        monkeypatch,
        ev,
        {"submissions": ["ABC"], "speakers": [s4.pk], "managed_recipients": "exclude"},
    )
    assert form.is_valid(), form.errors
    assert form._recipients == [{"submission": b, "slot": x, "speaker": s3}]
    assert form.unreachable_recipients == [s3]


def test_V2_006_BB_03(monkeypatch):
    ev = _make_event()
    s7 = _speaker(ev, user=False, email="s7@x.org")
    a = _submission(ev, [s7])
    sched = _schedule(ev)
    _talk_slot(a, sched, is_visible=False)
    s1 = _speaker(ev, email="s1@x.org")
    s5 = _speaker(ev, user=False, email="s5@x.org")
    form = _make_form(
        monkeypatch,
        ev,
        {"speakers": [s1.pk, s5.pk], "managed_recipients": "only"},
        filtered_submissions=ev.submissions.filter(pk=a.pk),
        has_filters=True,
    )
    assert form.is_valid(), form.errors
    assert form._recipients == [{"submission": a, "speaker": s7}, {"speaker": s5}]
    assert form.unreachable_recipients == []


def test_V2_006_BB_04(monkeypatch):
    ev = _make_event()
    form = _make_form(monkeypatch, ev, {"submissions": [], "speakers": []})
    assert not form.is_valid()
    assert (
        "Please select at least one filter or specific proposals/speakers as recipients."
        in form.non_field_errors()
    )


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_006_BB_05(monkeypatch):
    ev = _make_event()
    s3 = _speaker(ev, email="s3@x.org")
    b = _submission(ev, [s3], code="ABC")
    form = _make_form(monkeypatch, ev, {"submissions": ["ABC"]})
    assert form.is_valid(), form.errors
    assert form._recipients == [{"submission": b, "speaker": s3}]


def test_V2_006_BB_06(monkeypatch):
    ev = _make_event()
    s4 = _speaker(ev, user=False, email="s4@x.org")
    form = _make_form(monkeypatch, ev, {"speakers": [s4.pk]})
    assert form.is_valid(), form.errors
    assert form._recipients == [{"speaker": s4}]


def test_V2_006_BB_07(monkeypatch):
    ev = _make_event()
    s1 = _speaker(ev, email="s1@x.org")
    a = _submission(ev, [s1])
    x = _talk_slot(a, _schedule(ev), is_visible=True)
    form = _make_form(
        monkeypatch,
        ev,
        filtered_submissions=ev.submissions.filter(pk=a.pk),
        has_filters=True,
    )
    assert form.is_valid(), form.errors
    assert form._recipients == [{"submission": a, "slot": x, "speaker": s1}]


def test_V2_006_BB_08(monkeypatch):
    ev = _make_event()
    s1 = _speaker(ev, email="s1@x.org")
    a = _submission(ev, [s1])
    sched = _schedule(ev)
    x = _talk_slot(a, sched, is_visible=True)
    y = _talk_slot(a, sched, is_visible=True)
    form = _make_form(
        monkeypatch,
        ev,
        filtered_submissions=ev.submissions.filter(pk=a.pk),
        has_filters=True,
    )
    assert form.is_valid(), form.errors
    got = [(e["submission"], e["slot"], e["speaker"]) for e in form._recipients]
    assert len(got) == 2 and set(got) == {(a, x, s1), (a, y, s1)}
