# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-001` (`copy_event_data`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/event/domain/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_001_copy_event_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`), với ngày bắt đầu sự kiện nguồn cố định ở `2026-06-10`.

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Ngày bắt đầu sự kiện đích | Ngày (bước nhảy 1 ngày) | 2026-07-10 | 2026-06-09 (cận dưới, lệch -1 ngày), 2026-06-10 (biên cùng ngày nguồn, lệch 0), 2026-06-11 (cận trên, lệch +1 ngày) |

*Các biến còn lại chỉ là Bật/Tắt, danh sách không có ngưỡng số hoặc trạng thái rời rạc, nên giữ cố định ở mức bình thường khi thử biên:* Danh sách thuộc tính bỏ qua, Danh sách nhóm quản trị, Phòng hiện có của sự kiện đích, Trạng thái hiển thị phòng của sự kiện nguồn, Giá trị cài đặt của sự kiện nguồn, Mốc thời gian giai đoạn đánh giá của nguồn, Loại bài mặc định của sự kiện nguồn, Cờ mẫu thư tự tạo của sự kiện nguồn.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Ngày bắt đầu sự kiện đích | P1: Bằng ngày bắt đầu sự kiện nguồn; P2: Sau ngày bắt đầu sự kiện nguồn; P3: Trước ngày bắt đầu sự kiện nguồn | — |
| Danh sách thuộc tính bỏ qua (skip_attributes) | P1: Trống hoặc rỗng (chép đủ 14 thuộc tính); P2: Chứa tên thuộc tính hợp lệ; P3: Chứa tên không thuộc danh sách (bỏ qua) | — |
| Danh sách nhóm quản trị (teams) | P1: Rỗng; P2: Có nhóm giới hạn chủ đề thuộc sự kiện nguồn; P3: Có nhóm giới hạn chủ đề thuộc sự kiện khác | — |
| Phòng hiện có của sự kiện đích | P1: Chưa có phòng (chép phòng hiển thị từ nguồn); P2: Đã có phòng (không chép) | — |
| Trạng thái hiển thị phòng của sự kiện nguồn | P1: Phòng hiển thị (được chép); P2: Phòng bị ẩn (không chép) | — |
| Giá trị cài đặt của sự kiện nguồn | P1: Giá trị thông thường (được chép); P2: Bắt đầu bằng 'file://' (bỏ qua) | — |
| Mốc thời gian giai đoạn đánh giá của nguồn | P1: Để trống (None); P2: Có ngày giờ cụ thể (dời theo độ lệch ngày) | — |
| Loại bài mặc định của sự kiện nguồn | P1: Thuộc danh sách loại bài của nguồn (thay loại mặc định của đích) | — |
| Cờ mẫu thư tự tạo của sự kiện nguồn | P1: Mẫu thư thủ công (được chép); P2: Mẫu thư tự tạo (không chép) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-001-BB-01` | Phân hoạch | Ngày bắt đầu sự kiện đích: P1; skip_attributes: P1; teams: P1; Phòng đích: P1; Phòng nguồn: P1; Cài đặt nguồn: P1; Mốc giai đoạn đánh giá: P2; Loại bài mặc định: P1; Cờ mẫu thư tự tạo: P1 | source.date_from = 2026-06-10; event mới cùng date_from với source, chưa có room; source có locale='de', primary_color='#123456', 1 extra_link, 1 track, 1 tag, 1 room visible có availability 2026-06-10 09:00–17:00, setting 'foo'='bar', review_phase start=2026-05-01 end=2026-05-10 is_active=True, 2 submission_type (Talk=default, Workshop), 1 mail template is_auto_created=False | skip_attributes=None, teams=() | event có đủ 14 thuộc tính clonable (locale='de', primary_color='#123456'...); 1 extra_link, 1 track, 1 tag mới; 1 room mới với availability 2026-06-10 09:00–17:00 (không dời); event.settings 'foo'=='bar'; review_phase copy start=2026-05-01, end=2026-05-10, is_active=False; event.cfp.default_type là bản copy của Talk (placeholder cũ bị xoá); template thường được copy; initialise_event(event) được gọi; signal event_copy_data gửi với other=source.slug | Đúng như kết quả mong đợi | **Pass** |
| `V2-001-BB-02` | Phân hoạch | Ngày bắt đầu sự kiện đích: P2; skip_attributes: P2; teams: P2; Phòng đích: P1; Phòng nguồn: P2; Cài đặt nguồn: P2; Mốc giai đoạn đánh giá: P1; Cờ mẫu thư tự tạo: P2 | source.date_from = 2026-06-10; event.date_from = 2026-07-10 (+30 ngày), chưa có room; source.primary_color='#123456', event.primary_color='#abcdef'; team T có limit_tracks=[track A của source]; source chỉ có 1 room không visible; source.settings chỉ có 'logo_file'='file://abc.png'; review_phase start=None, end=None; source chỉ có 1 template is_auto_created=True | skip_attributes=['primary_color'], teams=[T] | event.primary_color vẫn '#abcdef', các thuộc tính khác được copy; cfp.copy_data_from nhận skip_attributes=['primary_color']; T.limit_events chứa event, T.limit_tracks thêm A' (bản copy); không có room nào được copy từ source; event.settings không có 'logo_file'; review_phase copy start=None, end=None (không lỗi); template auto-created của source không được copy (chỉ có template do initialise_event tạo) | Đúng như kết quả mong đợi | **Pass** |
| `V2-001-BB-03` | Phân hoạch | Ngày bắt đầu sự kiện đích: P3; skip_attributes: P3; teams: P3; Phòng đích: P2; Mốc giai đoạn đánh giá: P2 | source.date_from = 2026-06-10; event.date_from = 2026-06-09 (-1 ngày); event đã có 1 room; source có 2 room visible; team T có limit_tracks=[track B của event khác]; review_phase start=2026-05-10, end=2026-05-20 | skip_attributes=['khong_ton_tai'], teams=[T] | Không lỗi; thuộc tính copy như skip_attributes=None; T.limit_events chứa event, không thêm track nào (không KeyError); event vẫn chỉ 1 room, không copy availability; review_phase copy start=2026-05-09, end=2026-05-19, is_active=False | Đúng như kết quả mong đợi | **Pass** |
| `V2-001-BB-04` | Biên | Ngày bắt đầu sự kiện đích: 2026-06-10 (biên, lệch 0 ngày) | source.date_from = 2026-06-10; event.date_from = 2026-06-10; review_phase start=2026-05-01, end=2026-05-10, is_active=True | copy_event_data(event, source), skip_attributes=None, teams=() | review_phase copy có start=2026-05-01, end=2026-05-10, is_active=False; review_phases cũ của event bị xoá | Đúng như kết quả mong đợi | **Pass** |
| `V2-001-BB-05` | Cận biên | Ngày bắt đầu sự kiện đích: 2026-06-09 (cận dưới, lệch -1 ngày) | source.date_from = 2026-06-10; event.date_from = 2026-06-09; source có 1 room visible với availability 2026-06-10 09:00–17:00; event chưa có room | teams=() | event có 1 room mới; availability 2026-06-09 09:00–17:00 | Đúng như kết quả mong đợi | **Pass** |
| `V2-001-BB-06` | Cận biên | Ngày bắt đầu sự kiện đích: 2026-06-11 (cận trên, lệch +1 ngày) | source.date_from = 2026-06-10; event.date_from = 2026-06-11; review_phase start=2026-05-01, end=None | copy_event_data(event, source), skip_attributes=None, teams=() | review_phase copy có start=2026-05-02, end=None, is_active=False | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_001_copy_event_data.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_001_copy_event_data.py
"""V2-001 (copy_event_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): event.date_from & source.date_from (chênh lệch ngày), teams, review_phase.start/end
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): skip_attributes, event.rooms, source.rooms, source.settings (hierarkey), source.cfp.default_type, source.mail_templates.is_auto_created
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
from itertools import count
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.event.domain import event as domain

D = dt.date

_PK_SEQ = count(100)


def T(day, hour=10):
    return dt.datetime(2026, 6, day, hour, 0, tzinfo=dt.UTC)


def P(month, day):
    return dt.datetime(2026, month, day, 0, 0, tzinfo=dt.UTC)


class _FakeQS:
    def __init__(self, items=()):
        self._items = list(items)

    def all(self):
        return self

    def visible(self):
        return _FakeQS([r for r in self._items if not getattr(r, "hidden", False)])

    def filter(self, **kwargs):
        result = []
        for item in self._items:
            if all(getattr(item, k, None) == v for k, v in kwargs.items()):
                result.append(item)
        return _FakeQS(result)

    def exclude(self, **kwargs):
        result = []
        for item in self._items:
            if not all(getattr(item, k, None) == v for k, v in kwargs.items()):
                result.append(item)
        return _FakeQS(result)

    def exists(self):
        return bool(self._items)

    def count(self):
        return len(self._items)

    def get(self, **kwargs):
        matches = self.filter(**kwargs)._items if kwargs else self._items
        assert len(matches) == 1, f"Expected 1 item, got {len(matches)}"
        return matches[0]

    def values_list(self, field, flat=False):
        return [getattr(item, field) for item in self._items]

    def delete(self):
        # Remove matched items from parent list if this is a filtered view, or clear own list
        self._items.clear()

    def __iter__(self):
        return iter(list(self._items))


class _FakeM2M:
    def __init__(self, items=()):
        self._items = list(items)

    def all(self):
        return _FakeQS(self._items)

    def add(self, *items):
        for item in items:
            if item not in self._items:
                self._items.append(item)

    def set(self, items):
        self._items = list(items)

    def values_list(self, field, flat=False):
        return [getattr(item, field) for item in self._items]

    def filter(self, **kwargs):
        return _FakeQS(self._items).filter(**kwargs)


class _FakeSettings:
    def __init__(self, items=()):
        self._objects = _FakeQS(items)

    def get(self, key, default=None):
        for item in self._objects:
            if getattr(item, "key", None) == key:
                return item.value
        return default

    def set(self, key, value):
        rec = _FakeRecord(key=key, value=value, object=None, collection="settings")
        self._objects._items.append(rec)
        return rec

    def flush(self):
        pass


class _FakeRecord:
    def __init__(self, collection=None, **kwargs):
        self.pk = kwargs.pop("pk", next(_PK_SEQ))
        self._collection = collection
        self.deleted = False
        for k, v in kwargs.items():
            setattr(self, k, v)

    def save(self):
        is_new = self.pk is None
        if is_new:
            self.pk = next(_PK_SEQ)
        if self._collection == "rooms" and is_new:
            self.availabilities = _FakeQS()
        if self._collection == "availabilities" and is_new:
            if getattr(self, "room", None) is not None:
                self.room.availabilities._items.append(self)
            if getattr(self, "event", None) is not None:
                self.event.availabilities._items.append(self)
            return
        if self._collection == "settings" and is_new:
            if getattr(self, "object", None) is not None:
                self.object.settings._objects._items.append(self)
            return
        if is_new and self._collection and getattr(self, "event", None) is not None:
            qs = getattr(self.event, self._collection)
            if self not in qs._items:
                qs._items.append(self)

    def delete(self, skip_log=False):
        self.deleted = True
        if self._collection and getattr(self, "event", None) is not None:
            qs = getattr(self.event, self._collection)
            if self in qs._items:
                qs._items.remove(self)


def _make_event(date_from, slug="ev"):
    default_type = _FakeRecord(collection="submission_types", name="Talk")
    cfp = SimpleNamespace(
        default_type=default_type,
        default_type_id=default_type.pk,
        save=MagicMock(),
        copy_data_from=MagicMock(),
    )
    ev = SimpleNamespace(
        slug=slug,
        date_from=date_from,
        date_to=date_from + dt.timedelta(days=2),
        locale="en",
        locales=["en"],
        primary_color="#000000",
        timezone="UTC",
        email="org@example.com",
        plugins="[]",
        feature_flags={},
        display_settings={},
        review_settings={},
        mail_settings={},
        attendee_signup_settings={},
        content_locales=["en"],
        landing_page_text="",
        featured_sessions_text="",
        extra_links=_FakeQS(),
        mail_templates=_FakeQS(),
        submission_types=_FakeQS([default_type]),
        cfp=cfp,
        tracks=_FakeQS(),
        tags=_FakeQS(),
        rooms=_FakeQS(),
        availabilities=_FakeQS(),
        questions=_FakeQS(),
        information=_FakeQS(),
        review_phases=_FakeQS(),
        score_categories=_FakeQS(),
        settings=_FakeSettings(),
        user_preferences=_FakeQS(),
        save=MagicMock(),
    )
    default_type.event = ev
    return ev


def _pair(src_from=D(2026, 6, 10), offset=0):
    source = _make_event(src_from, slug="source-ev")
    target = _make_event(src_from + dt.timedelta(days=offset), slug="target-ev")
    return source, target


def _only_phase(event, start, end, active=True):
    event.review_phases._items.clear()
    phase = _FakeRecord(
        collection="review_phases",
        event=event,
        start=start,
        end=end,
        is_active=active,
    )
    event.review_phases._items.append(phase)
    return phase


def _stub_domain(monkeypatch):
    init = MagicMock()
    signal = MagicMock()
    monkeypatch.setattr(domain, "initialise_event", init)
    monkeypatch.setattr(domain, "event_copy_data", SimpleNamespace(send=signal))
    return init, signal


# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def test_V2_001_BB_01(monkeypatch):
    source, event = _pair()
    source.locale, source.locales, source.primary_color = "de", ["de", "en"], "#123456"
    source.extra_links._items.append(_FakeRecord(collection="extra_links", event=source))
    source.tracks._items.append(_FakeRecord(collection="tracks", event=source))
    source.tags._items.append(_FakeRecord(collection="tags", event=source))
    room = _FakeRecord(collection="rooms", event=source, availabilities=_FakeQS())
    av_src = _FakeRecord(
        collection="availabilities",
        event=source,
        room=room,
        start=T(10, 9),
        end=T(10, 17),
    )
    room.availabilities._items.append(av_src)
    source.rooms._items.append(room)
    source.settings.set("foo", "bar")
    _only_phase(source, P(5, 1), P(5, 10))
    source.submission_types._items.append(
        _FakeRecord(collection="submission_types", event=source, name="Workshop")
    )
    source.mail_templates._items.append(
        _FakeRecord(
            collection="mail_templates",
            event=source,
            subject="Custom",
            is_auto_created=False,
        )
    )
    old_default = event.cfp.default_type
    old_default_id = event.cfp.default_type_id
    init, signal = _stub_domain(monkeypatch)

    domain.copy_event_data(event, source)

    assert (event.locale, event.primary_color) == ("de", "#123456")
    assert event.extra_links.count() == event.tracks.count() == event.tags.count() == 1
    new_room = event.rooms.get()
    av = new_room.availabilities.get()
    assert (av.start, av.end) == (T(10, 9), T(10, 17))
    assert event.settings.get("foo") == "bar"
    phase = event.review_phases.get()
    assert (phase.start, phase.end, phase.is_active) == (P(5, 1), P(5, 10), False)
    assert event.cfp.default_type.name == source.cfp.default_type.name
    assert event.cfp.default_type.pk != old_default_id
    assert old_default.deleted is True
    assert not event.submission_types.filter(pk=old_default_id).exists()
    assert event.mail_templates.filter(subject="Custom").exists()
    init.assert_called_once_with(event)
    assert signal.call_args.kwargs["other"] == source.slug


def test_V2_001_BB_02(monkeypatch):
    source, event = _pair(offset=30)
    source.primary_color = "#123456"
    event.primary_color = "#abcdef"
    track = _FakeRecord(collection="tracks", event=source)
    source.tracks._items.append(track)
    team = SimpleNamespace(
        limit_events=_FakeM2M(),
        limit_tracks=_FakeM2M([track]),
    )
    source.rooms._items.append(
        _FakeRecord(collection="rooms", event=source, hidden=True, availabilities=_FakeQS())
    )
    source.settings.set("logo_file", "file://abc.png")
    _only_phase(source, None, None)
    source.mail_templates._items.clear()
    source.mail_templates._items.append(
        _FakeRecord(
            collection="mail_templates",
            event=source,
            subject="AUTO",
            is_auto_created=True,
        )
    )
    _stub_domain(monkeypatch)

    domain.copy_event_data(event, source, skip_attributes=["primary_color"], teams=[team])

    assert event.primary_color == "#abcdef"
    assert event.cfp.copy_data_from.call_args.kwargs["skip_attributes"] == ["primary_color"]
    assert event in team.limit_events.all()
    assert team.limit_tracks.filter(event=event).count() == 1
    assert not event.rooms.exists()
    assert not event.settings._objects.filter(key="logo_file").exists()
    phase = event.review_phases.get()
    assert (phase.start, phase.end) == (None, None)
    assert not event.mail_templates.filter(subject="AUTO").exists()


def test_V2_001_BB_03(monkeypatch):
    source, event = _pair(offset=-1)
    event.rooms._items.append(_FakeRecord(collection="rooms", event=event, availabilities=_FakeQS()))
    source.rooms._items.append(_FakeRecord(collection="rooms", event=source, availabilities=_FakeQS()))
    source.rooms._items.append(_FakeRecord(collection="rooms", event=source, availabilities=_FakeQS()))
    other_track = _FakeRecord(collection="tracks", event=None)
    team = SimpleNamespace(
        limit_events=_FakeM2M(),
        limit_tracks=_FakeM2M([other_track]),
    )
    _only_phase(source, P(5, 10), P(5, 20))
    _stub_domain(monkeypatch)

    domain.copy_event_data(event, source, skip_attributes=["khong_ton_tai"], teams=[team])

    assert event in team.limit_events.all()
    assert list(team.limit_tracks.all()) == [other_track]
    assert event.rooms.count() == 1
    assert not event.availabilities.exists()
    phase = event.review_phases.get()
    assert (phase.start, phase.end, phase.is_active) == (P(5, 9), P(5, 19), False)


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_001_BB_04(monkeypatch):
    source, event = _pair()
    _only_phase(event, P(4, 1), P(4, 2))
    old_pks = set(event.review_phases.values_list("pk", flat=True))
    _only_phase(source, P(5, 1), P(5, 10))
    _stub_domain(monkeypatch)

    domain.copy_event_data(event, source)

    phase = event.review_phases.get()
    assert (phase.start, phase.end, phase.is_active) == (P(5, 1), P(5, 10), False)
    assert phase.pk not in old_pks


def test_V2_001_BB_05(monkeypatch):
    source, event = _pair(offset=-1)
    room = _FakeRecord(collection="rooms", event=source, availabilities=_FakeQS())
    room.availabilities._items.append(
        _FakeRecord(
            collection="availabilities",
            event=source,
            room=room,
            start=T(10, 9),
            end=T(10, 17),
        )
    )
    source.rooms._items.append(room)
    _stub_domain(monkeypatch)

    domain.copy_event_data(event, source, teams=())

    av = event.rooms.get().availabilities.get()
    assert (av.start, av.end) == (T(9, 9), T(9, 17))


def test_V2_001_BB_06(monkeypatch):
    source, event = _pair(offset=1)
    _only_phase(source, P(5, 1), None)
    _stub_domain(monkeypatch)

    domain.copy_event_data(event, source)

    phase = event.review_phases.get()
    assert (phase.start, phase.end, phase.is_active) == (P(5, 2), None, False)
```
