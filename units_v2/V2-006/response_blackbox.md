# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-006` (`WriteSessionMailForm.clean`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/mail/interfaces/forms/compose.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_006_WriteSessionMailForm_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số bài nộp chọn thêm (submissions) | Số lượng phần tử (bước nhảy 1) | 2 bài nộp | 0 bài (biên rỗng, không thể < 0), 1 bài (cận trên) |
| Số diễn giả chọn thêm (speakers) | Số lượng phần tử (bước nhảy 1) | 2 diễn giả | 0 diễn giả (biên rỗng, không thể < 0), 1 diễn giả (cận trên) |
| Số khung giờ hiển thị trên lịch hiện tại | Số lượng phần tử (bước nhảy 1) | 3 khung giờ | 0 khung giờ (biên rỗng, không thể < 0), 1 khung giờ (cận trên), 2 khung giờ (nhiều khung giờ) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Cờ lọc bài nộp, Trạng thái tổng hợp nguồn người nhận, Bộ lọc diễn giả quản lý, Email hiệu lực của diễn giả.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Cờ lọc bài nộp (has_filters) | P1: Bật (True); P2: Tắt (False) | — |
| Số bài nộp chọn thêm (submissions) | P1: Rỗng (0 bài); P2: Từ 1 mã bài trở lên | — |
| Số diễn giả chọn thêm (speakers) | P1: Rỗng (0 diễn giả); P2: Từ 1 diễn giả trở lên | — |
| Trạng thái tổng hợp nguồn người nhận | P1: Có ít nhất một nguồn người nhận (bộ lọc hoặc bài nộp hoặc diễn giả) | I1: Cả ba nguồn đều rỗng (báo lỗi ValidationError) |
| Số khung giờ hiển thị trên lịch hiện tại | P1: Chưa có lịch; P2: Có lịch với ít nhất 1 khung giờ hiển thị; P3: Có lịch nhưng 0 khung giờ hiển thị | — |
| Bộ lọc diễn giả quản lý (managed_recipients) | P1: Không lọc (None); P2: 'exclude' (giữ diễn giả có tài khoản); P3: 'only' (giữ diễn giả không có tài khoản) | — |
| Email hiệu lực của diễn giả | P1: Có email; P2: Trống (đưa vào danh sách không liên hệ được) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-006-BB-01` | Phân hoạch | has_filters: P1; submissions: P1; speakers: P1; Nguồn người nhận: P1; Khung giờ lịch: P1; managed_recipients: P1; Email diễn giả: P1 | filtered_submissions=[sub A (speakers S1,S2 đều có email)]; event không có current_schedule | has_filters=True, submissions=[], speakers=[], managed_recipients=None | form.is_valid()==True; _recipients==[{'submission':A,'speaker':S1},{'submission':A,'speaker':S2}]; unreachable_recipients==[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-006-BB-02` | Phân hoạch | has_filters: P2; submissions: P2; speakers: P2; Nguồn người nhận: P1; Khung giờ lịch: P2; managed_recipients: P2; Email diễn giả: P2 | sub B code='ABC' có speaker S3 (user_id=5, effective_email=''); current_schedule có slot X (is_visible=True) của B; S4.user_id=None | has_filters=False, submissions=['ABC'], speakers=[S4], managed_recipients='exclude' | _recipients==[{'submission':B,'slot':X,'speaker':S3}] (entry của S4 bị loại); unreachable_recipients==[S3] | Đúng như kết quả mong đợi | **Pass** |
| `V2-006-BB-03` | Phân hoạch | has_filters: P1; submissions: P1; speakers: P2; Nguồn người nhận: P1; Khung giờ lịch: P3; managed_recipients: P3; Email diễn giả: P1 | filtered_submissions=[sub A (speaker S7 user_id=None, có email)]; current_schedule có, A chỉ có slot is_visible=False (0 khung giờ hiển thị); S1.user_id=5, S5.user_id=None, đều có email | has_filters=True, speakers=[S1,S5], managed_recipients='only' | _recipients==[{'submission':A,'speaker':S7},{'speaker':S5}] (entry của A không có khoá 'slot'; S1 bị loại); unreachable_recipients==[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-006-BB-04` | Phân hoạch | has_filters: P2; submissions: P1 (0 bài); speakers: P1 (0 diễn giả); Nguồn người nhận: I1 | has_filters=False | submissions=[], speakers=[] | form.is_valid()==False; non_field_errors chứa 'Please select at least one filter or specific proposals/speakers as recipients.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-006-BB-05` | Biên | Số bài nộp chọn thêm: 1 bài (cận trên biên 0) | sub B code='ABC' speaker S3; has_filters=False | submissions=['ABC'] | _recipients==[{'submission':B,'speaker':S3}] | Đúng như kết quả mong đợi | **Pass** |
| `V2-006-BB-06` | Biên | Số diễn giả chọn thêm: 1 diễn giả (cận trên biên 0) | has_filters=False | speakers=[S4] | _recipients==[{'speaker':S4}] | Đúng như kết quả mong đợi | **Pass** |
| `V2-006-BB-07` | Biên | Số khung giờ hiển thị: 1 khung giờ (cận trên biên 0) | current_schedule có slot X (is_visible=True) của sub A | has_filters=True (A, speaker S1) | _recipients==[{'submission':A,'slot':X,'speaker':S1}] | Đúng như kết quả mong đợi | **Pass** |
| `V2-006-BB-08` | Cận biên | Số khung giờ hiển thị: 2 khung giờ | A có 2 slot visible X,Y; speaker S1 | has_filters=True | 2 entry: (A,X,S1), (A,Y,S1) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_006_WriteSessionMailForm_clean.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_006_WriteSessionMailForm_clean.py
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
```
