"""V2-002 (SubmissionOrgaForm.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): số event.content_locales, số submission_types & duration.required, event.submission_types
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Input [self, event, anonymise] → instance, Input [self, event, anonymise] → slot wip của instance (start not null), anonymise, Input [self, event, anonymise] → instance.anonymised (khi anonymise), event.tags tồn tại, feature flag present_multiple_times, event.has_active_tracks, instance
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.common.text.phrases import phrases
from pretalx.submission.interfaces.forms.submission import SubmissionOrgaForm
from pretalx.submission.models import Submission

DURATION_HELP = " " + str(phrases.base.duration_help)

BASE_DURATION_HELP = str(Submission._meta.get_field("duration").help_text)


class _DummyQuery:
    def __init__(self, items=()):
        self._items = list(items)

    def all(self):
        return self

    def first(self):
        return self._items[0] if self._items else None

    def exists(self):
        return bool(self._items)

    def filter(self, *args, **kwargs):
        return self

    def select_related(self, *args, **kwargs):
        return self

    def order_by(self, *args, **kwargs):
        return self

    def visible(self):
        return self

    def values_list(self, *args, **kwargs):
        return self._items

    def count(self):
        return len(self._items)

    def __len__(self):
        return len(self._items)

    def __iter__(self):
        return iter(self._items)


def _make_orga_event(
    *,
    tags=(),
    submission_types=("t1", "t2"),
    tracks=(),
    rooms=("r1",),
    has_active_tracks=False,
    content_locales=("en",),
    present_multiple_times=False,
    attendee_signup=False,
):
    return SimpleNamespace(
        cfp=SimpleNamespace(
            settings={"count_length_in": "chars"},
            fields={},
            tag_limits=(None, None),
        ),
        submission_types=_DummyQuery(submission_types),
        tags=_DummyQuery(tags),
        rooms=SimpleNamespace(visible=lambda: _DummyQuery(rooms)),
        tracks=_DummyQuery(tracks),
        has_active_tracks=has_active_tracks,
        content_locales=list(content_locales),
        named_content_locales=[(loc, loc) for loc in content_locales],
        get_feature_flag=lambda name: {
            "present_multiple_times": present_multiple_times,
            "attendee_signup": attendee_signup,
        }.get(name, False),
    )


def _make_submission(monkeypatch, *, pk=None, state="submitted", title="Title", abstract="", slots=(), anonymised=None):
    monkeypatch.setattr(
        Submission,
        "slots",
        property(lambda s: getattr(s, "_stub_slots", _DummyQuery())),
    )
    monkeypatch.setattr(
        Submission,
        "tags",
        property(lambda s: getattr(s, "_stub_tags", _DummyQuery())),
    )
    inst = Submission(pk=pk, state=state, title=title, abstract=abstract)
    inst._state.adding = pk is None
    inst._stub_slots = _DummyQuery(slots)
    inst._stub_tags = _DummyQuery()
    inst.anonymised = anonymised
    return inst


def _at(hour, minute=0):
    return dt.datetime(2026, 6, 10, hour, minute, tzinfo=dt.UTC)


# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def test_V2_002_BB_01():
    ev = _make_orga_event(
        submission_types=("t1", "t2"),
        tags=(),
        has_active_tracks=False,
        content_locales=("en",),
        present_multiple_times=False,
    )
    form = SubmissionOrgaForm(ev)
    state = form.fields["state"]
    assert "draft" not in [c[0] for c in state.choices]
    assert state.initial == "submitted"
    assert {"room", "start", "end"} <= set(form.fields)
    assert not {"tags", "track", "content_locale", "slot_count"} & set(form.fields)
    assert form.fields["duration"].help_text.endswith(DURATION_HELP)


def test_V2_002_BB_02(monkeypatch):
    tag = SimpleNamespace(pk=1, name="Tag 1")
    track = SimpleNamespace(pk=2, name="Track 1", attendee_signup_required=False)
    room = SimpleNamespace(pk=3, name="Room 1")
    ev = _make_orga_event(
        tags=[tag],
        tracks=[track],
        rooms=[room],
        submission_types=("t1",),
        has_active_tracks=True,
        content_locales=("en", "de"),
        present_multiple_times=True,
    )
    slot = SimpleNamespace(room=room, local_start=_at(10), local_end=_at(10, 30))
    inst = _make_submission(monkeypatch, pk=10, state="accepted", slots=[slot])

    form = SubmissionOrgaForm(ev, instance=inst)

    assert "state" not in form.fields
    assert form.fields["room"].initial == room
    assert form.fields["start"].initial == slot.local_start
    assert form.fields["end"].initial == slot.local_end
    assert list(form.fields["tags"].queryset) == [tag]
    assert form.fields["tags"].required is False
    assert "slot_count" in form.fields
    assert list(form.fields["track"].queryset) == [track]
    assert form.fields["content_locale"].choices == ev.named_content_locales
    assert form.fields["duration"].help_text == BASE_DURATION_HELP


def test_V2_002_BB_03(monkeypatch):
    ev = _make_orga_event()
    inst = _make_submission(monkeypatch, pk=11, state="confirmed", slots=())
    form = SubmissionOrgaForm(ev, instance=inst)
    for name in ("room", "start", "end"):
        assert form.fields[name].initial is None


def test_V2_002_BB_04(monkeypatch):
    ev = _make_orga_event()
    inst = _make_submission(monkeypatch, pk=12, state="submitted")
    form = SubmissionOrgaForm(ev, instance=inst)
    assert not {"state", "room", "start", "end"} & set(form.fields)


def test_V2_002_BB_05(monkeypatch):
    ev = _make_orga_event()
    inst = _make_submission(
        monkeypatch,
        pk=13,
        title="Real",
        abstract="Abs",
        anonymised={"title": "Anon"},
    )
    form = SubmissionOrgaForm(ev, instance=inst, anonymise=True)
    assert form.initial["title"] == "Anon"
    assert form.initial["abstract"] == "Abs"
    assert form.instance is not inst and form.instance.pk is None
    assert "state" not in form.fields


def test_V2_002_BB_06(monkeypatch):
    ev = _make_orga_event()
    inst = _make_submission(monkeypatch, pk=14, title="Real", anonymised=None)
    form = SubmissionOrgaForm(ev, instance=inst, anonymise=True)
    assert form.initial["title"] == "Real"


# NGHI LỖI: anonymise=True không kiểm tra instance None (AttributeError)
def test_V2_002_BB_07():
    ev = _make_orga_event()
    SubmissionOrgaForm(ev, anonymise=True)


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.fixture
def norm_ev():
    """Dựng event ở trạng thái Norm chung cho tất cả các biến nền (OFAT)."""
    return _make_orga_event(
        content_locales=("en", "de", "fr"),
        submission_types=("t1", "t2", "t3"),
    )


def test_V2_002_BB_12_content_locales_near_lower_0(norm_ev):
    """Cận biên dưới (B - 1 = 0): len(event.content_locales) == 0, các biến khác = Norm."""
    norm_ev.content_locales = []
    norm_ev.named_content_locales = []
    form = SubmissionOrgaForm(norm_ev)
    assert "content_locale" in form.fields
    assert list(form.fields["content_locale"].choices) == []


def test_V2_002_BB_09(norm_ev):
    """Biên (B = 1): len(event.content_locales) == 1, các biến khác = Norm."""
    norm_ev.content_locales = ["en"]
    norm_ev.named_content_locales = [("en", "en")]
    assert "content_locale" not in SubmissionOrgaForm(norm_ev).fields


def test_V2_002_BB_10(norm_ev):
    """Cận biên trên (B + 1 = 2): len(event.content_locales) == 2, các biến khác = Norm."""
    norm_ev.content_locales = ["en", "de"]
    norm_ev.named_content_locales = [("en", "en"), ("de", "de")]
    form = SubmissionOrgaForm(norm_ev)
    assert form.fields["content_locale"].choices == norm_ev.named_content_locales


def test_V2_002_BB_13_submission_types_near_lower_0():
    """Cận biên dưới (B - 1 = 0): event.submission_types có 0 phần tử, các biến khác = Norm."""
    ev = _make_orga_event(content_locales=("en", "de", "fr"), submission_types=())
    form = SubmissionOrgaForm(ev)
    assert form.fields["duration"].help_text == BASE_DURATION_HELP


def test_V2_002_BB_12():
    """Biên (B = 1): event.submission_types có 1 phần tử, các biến khác = Norm."""
    ev = _make_orga_event(content_locales=("en", "de", "fr"), submission_types=("t1",))
    form = SubmissionOrgaForm(ev)
    assert form.fields["duration"].help_text == BASE_DURATION_HELP


def test_V2_002_BB_13():
    """Cận biên trên (B + 1 = 2): event.submission_types có 2 phần tử, các biến khác = Norm."""
    ev = _make_orga_event(content_locales=("en", "de", "fr"), submission_types=("t1", "t2"))
    form = SubmissionOrgaForm(ev)
    assert form.fields["duration"].help_text == BASE_DURATION_HELP + DURATION_HELP
