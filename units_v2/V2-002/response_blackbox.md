# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-002` (`SubmissionOrgaForm.__init__`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/interfaces/forms/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_002_SubmissionOrgaForm___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số ngôn ngữ nội dung của sự kiện | Số lượng (bước nhảy 1) | 3 ngôn ngữ (Anh, Đức, Pháp) | 0 ngôn ngữ (cận dưới), 1 ngôn ngữ (biên), 2 ngôn ngữ (cận trên) |
| Số loại bài nộp của sự kiện (khi thời lượng không bắt buộc) | Số lượng (bước nhảy 1) | 3 loại bài | 0 loại (cận dưới), 1 loại (biên), 2 loại (cận trên) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Trạng thái bài nộp truyền vào, Lịch chiếu nháp của bài nộp, Chế độ ẩn danh, Dữ liệu ẩn danh đi kèm (khi bật chế độ ẩn danh), Nhãn (tag) của sự kiện, Tính năng trình bày nhiều lần, Chủ đề (track) đang hoạt động của sự kiện.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số ngôn ngữ nội dung của sự kiện | P1: Đúng 1 ngôn ngữ; P2: Từ 2 ngôn ngữ trở lên | I1: 0 ngôn ngữ (danh sách rỗng) |
| Số loại bài nộp của sự kiện (khi thời lượng không bắt buộc) | P1: Đúng 1 loại bài; P2: Từ 2 loại bài trở lên | I1: 0 loại bài (danh sách rỗng) |
| Trạng thái bài nộp truyền vào | P1: Bài mới; P2: Đã duyệt / đã xác nhận; P3: Đã lưu ở trạng thái khác | — |
| Lịch chiếu nháp của bài nộp | P1: Có lịch chiếu (đã có giờ bắt đầu); P2: Không có lịch | — |
| Chế độ ẩn danh | P1: Tắt; P2: Bật | — |
| Dữ liệu ẩn danh đi kèm (khi bật chế độ ẩn danh) | P1: Có dữ liệu ẩn danh; P2: Trống / không có | — |
| Nhãn (tag) của sự kiện | P1: Có ít nhất 1 nhãn; P2: Không có nhãn nào | — |
| Tính năng trình bày nhiều lần | P1: Bật; P2: Tắt | — |
| Chủ đề (track) đang hoạt động của sự kiện | P1: Có chủ đề hoạt động; P2: Không có | — |

## 3. Bảng Test Case Hộp đen hợp nhất (13 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-002-BB-01` | Phân hoạch | instance: P1; anonymise: P1; event.tags: P2; present_multiple_times: P2; has_active_tracks: P2; content_locales: P1; submission_types: P2 | event có 2 type, duration không required, không tag, không track active, 1 content locale, flag present_multiple_times tắt | SubmissionOrgaForm(event) | Có field 'state' (không có choice 'draft', initial='submitted'); có room/start/end; không có tags, track, content_locale, slot_count; help_text duration có thêm duration_help | Đúng như kết quả mong đợi | **Pass** |
| `V2-002-BB-02` | Phân hoạch | instance: P2; slot wip: P1; event.tags: P1; present_multiple_times: P1; has_active_tracks: P1; content_locales: P2; submission_types: P1 | instance accepted có slot wip room R1 start 10:00 end 10:30; event có tag T1, track active T1, content_locales ['en','de'], 1 type, flag present_multiple_times bật | SubmissionOrgaForm(event, instance=inst) | Không có 'state'; room.initial=R1, start/end initial = local_start/local_end; tags queryset={T1} required=False; có 'slot_count'; track queryset={T1}; content_locale.choices = named_content_locales; help_text duration không thêm duration_help | Đúng như kết quả mong đợi | **Pass** |
| `V2-002-BB-03` | Phân hoạch | instance: P2; slot wip: P2 | instance confirmed không slot | Form(event, instance=inst) | Có room/start/end với initial=None | Đúng như kết quả mong đợi | **Pass** |
| `V2-002-BB-04` | Phân hoạch | instance: P3 | instance submitted | Form(event, instance=inst) | Không có 'state', không có room/start/end | Đúng như kết quả mong đợi | **Pass** |
| `V2-002-BB-05` | Phân hoạch | anonymise: P2; instance.anonymised: P1 | inst title='Real', anonymised={'title':'Anon'} | Form(event, instance=inst, anonymise=True) | initial['title']='Anon'; các field khác lấy từ instance; form.instance là instance mới (không bind instance cũ); không có 'state' | Đúng như kết quả mong đợi | **Pass** |
| `V2-002-BB-06` | Phân hoạch | anonymise: P2; instance.anonymised: P2 | inst title='Real', anonymised=None | Form(event, instance=inst, anonymise=True) | initial['title']='Real' | Đúng như kết quả mong đợi | **Pass** |
| `V2-002-BB-07` | Phân hoạch | instance: P1; anonymise: P2 | - | Form(event, anonymise=True) không instance | Mong đợi: lỗi rõ ràng hoặc form rỗng; thực tế AttributeError 'NoneType' object has no attribute 'anonymised' [NGHI LỖI: anonymise=True không kiểm tra instance None] | Fail (NGHI LỖI: anonymise=True không kiểm tra instance None (AttributeError)) | **Fail** |
| `V2-002-BB-08` | Cận biên | event.content_locales: len = 0 (B - 1, ngoài miền hợp lệ) | submission_types=3 (Norm), anonymise=False, instance=None | SubmissionOrgaForm(event) với content_locales=[] | Giữ field content_locale với choices=[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-002-BB-09` | Biên | event.content_locales: len = 1 (B) | submission_types=3 (Norm), anonymise=False, instance=None | SubmissionOrgaForm(event) với content_locales=['en'] | Không có field 'content_locale' | Đúng như kết quả mong đợi | **Pass** |
| `V2-002-BB-10` | Cận biên | event.content_locales: len = 2 (B + 1) | submission_types=3 (Norm), anonymise=False, instance=None | SubmissionOrgaForm(event) với content_locales=['en','de'] | Có field 'content_locale', choices = named_content_locales | Đúng như kết quả mong đợi | **Pass** |
| `V2-002-BB-11` | Cận biên | event.submission_types: count = 0 (B - 1, ngoài miền hợp lệ) | content_locales=['en','de','fr'] (Norm), duration không bắt buộc, anonymise=False, instance=None | SubmissionOrgaForm(event) với 0 submission_type (stub rỗng) | help_text của duration không thêm duration_help | Đúng như kết quả mong đợi | **Pass** |
| `V2-002-BB-12` | Biên | event.submission_types: count = 1 (B) | content_locales=['en','de','fr'] (Norm), duration không bắt buộc, anonymise=False, instance=None | SubmissionOrgaForm(event) với 1 submission_type | help_text của duration không thêm duration_help | Đúng như kết quả mong đợi | **Pass** |
| `V2-002-BB-13` | Cận biên | event.submission_types: count = 2 (B + 1) | content_locales=['en','de','fr'] (Norm), duration không bắt buộc, anonymise=False, instance=None | SubmissionOrgaForm(event) với 2 submission_type | help_text của duration có thêm duration_help | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_002_SubmissionOrgaForm___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_002_SubmissionOrgaForm___init.py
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
```
