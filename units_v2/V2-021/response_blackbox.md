# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-021` (`post_create_event`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/event/domain/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_021_post_create_event.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số khoá có giá trị trong display_settings | Số lượng phần tử (bước nhảy 1) | 2 khoá | 0, 1, 2 khoá (không thể < 0; 0 không lưu, ≥1 có lưu) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Hạn nộp bài (deadline), Ảnh đại diện sự kiện (event.logo), Quyền điều khiển của người dùng (user.teams).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Hạn nộp bài (deadline) | P1: None (không đổi hạn nộp); P2: ngày giờ hợp lệ không kèm múi giờ | P3: kiểu không phải ngày giờ (vd chuỗi) → TypeError |
| Số khoá có giá trị trong display_settings | P1: None hoặc rỗng; P2: có từ 1 khoá có giá trị trở lên; P3: tất cả khoá đều rỗng/None | — |
| Ảnh đại diện sự kiện (event.logo) | P1: không có ảnh; P2: có tệp ảnh | — |
| Quyền điều khiển của người dùng (user.teams) | P1: có nhóm thuộc đơn vị với đủ 3 quyền (tất cả sự kiện, sửa cài đặt sự kiện, sửa bài nộp); P2: không có nhóm đủ quyền hoặc thuộc đơn vị khác | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-021-BB-01` | Phân hoạch | deadline: P1; display_settings: P1; event.logo: P1; user.teams (quyền điều khiển): P1 | event mới, không logo; user thuộc team của event.organiser với all_events=True, can_change_event_settings=True, can_change_submissions=True | deadline=None, display_settings=None | event.cfp.deadline không đổi; không gọi event.save(update_fields=['display_settings']); không gọi process_image; không tạo Team mới | Đúng như kết quả mong đợi | **Pass** |
| `V2-021-BB-02` | Phân hoạch | deadline: P2; display_settings: P2; event.logo: P2; user.teams (quyền điều khiển): P2 (team thiếu can_change_submissions) | event.timezone='Europe/Berlin'; event.logo có file ảnh; event.display_settings={'header_pattern':''}; user chỉ có team organiser all_events=True, can_change_event_settings=True, can_change_submissions=False | deadline=datetime(2027,1,1,12,0) (naive), display_settings={'header_pattern':'topo','imprint_url':''} | event.cfp.deadline == datetime(2027,1,1,12,0,tzinfo=event.tz) và cfp đã save; event.display_settings['header_pattern']=='topo', 'imprint_url' không bị ghi; event.save(update_fields=['display_settings']) gọi 1 lần; event.process_image('logo') gọi đúng 1 lần; tạo Team mới 'Team <event.name>' (can_change_event_settings=True, can_change_submissions=True), user là member, limit_events chứa event | Đúng như kết quả mong đợi | **Pass** |
| `V2-021-BB-03` | Phân hoạch | deadline: P1; display_settings: P3; event.logo: P1; user.teams (quyền điều khiển): P2 (team đủ quyền nhưng thuộc organiser khác) | event.display_settings ban đầu = X; không logo; user có team đủ cờ nhưng ở organiser khác | deadline=None, display_settings={'header_pattern':'','imprint_url':None} | display_settings giữ nguyên X, không gọi event.save(update_fields=['display_settings']); tạo 1 Team mới trong event.organiser (số team của organiser tăng 1), user là member | Đúng như kết quả mong đợi | **Pass** |
| `V2-021-BB-04` | Phân hoạch | deadline: P3; display_settings: P1; event.logo: P1; user.teams (quyền điều khiển): P1 | event.timezone='Europe/Berlin'; user có team đủ quyền | deadline='2027-01-01', display_settings=None | TypeError (str.replace không nhận keyword tzinfo); cfp không đổi | Đúng như kết quả mong đợi | **Pass** |
| `V2-021-BB-05` | Biên | display_settings: 0 khoá có giá trị (P3) | event.display_settings ban đầu = X | display_settings={'header_pattern':'','imprint_url':None} | display_settings giữ nguyên X; không gọi event.save(update_fields=['display_settings']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-021-BB-06` | Cận biên | display_settings: 1 khoá có giá trị | event.display_settings ban đầu = {'header_pattern':''} | display_settings={'header_pattern':'topo','imprint_url':None} | event.display_settings['header_pattern']=='topo'; event.save(update_fields=['display_settings']) gọi đúng 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-021-BB-07` | Cận biên | display_settings: 2 khoá có giá trị | event.display_settings ban đầu = {'header_pattern':''} | display_settings={'header_pattern':'topo','imprint_url':'https://example.org'} | Cập nhật cả header_pattern và imprint_url; event.save(update_fields=['display_settings']) gọi đúng 1 lần | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_021_post_create_event.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_021_post_create_event.py
"""V2-021 (post_create_event) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): display_settings
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): deadline, event.logo, user.teams (quyền điều khiển)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
from types import SimpleNamespace
from unittest.mock import MagicMock
from zoneinfo import ZoneInfo

import pytest
from django.db import transaction

from pretalx.event.domain import event as domain


class _DummyM2M:
    def __init__(self):
        self._items = []

    def add(self, *items):
        self._items.extend(items)

    def all(self):
        return list(self._items)


class _DummyTeamQuery:
    def __init__(self, teams=None):
        self._teams = list(teams or [])

    def filter(self, **kwargs):
        matched = [
            t
            for t in self._teams
            if all(getattr(t, k, None) == v for k, v in kwargs.items())
        ]
        return _DummyTeamQuery(matched)

    def exists(self):
        return bool(self._teams)

    def count(self):
        return len(self._teams)

    def get(self, **kwargs):
        for t in self._teams:
            if all(getattr(t, k, None) == v for k, v in kwargs.items()):
                return t
        raise LookupError(f"Team not found for {kwargs}")

    def create(self, **kwargs):
        team = SimpleNamespace(
            **kwargs,
            members=_DummyM2M(),
            limit_events=_DummyM2M(),
        )
        self._teams.append(team)
        return team


@pytest.fixture(autouse=True)
def noop_atomic(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: self)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: False)


@pytest.fixture
def organiser():
    return SimpleNamespace(pk=1, teams=_DummyTeamQuery())


@pytest.fixture
def event(organiser):
    return SimpleNamespace(
        pk=10,
        name="Conf",
        organiser=organiser,
        timezone="UTC",
        tz=dt.UTC,
        cfp=SimpleNamespace(deadline=None, save=MagicMock()),
        display_settings={},
        logo=None,
        save=MagicMock(),
        process_image=MagicMock(),
    )


@pytest.fixture
def user():
    return SimpleNamespace(pk=100, teams=_DummyTeamQuery())


def _control_team(user, organiser, **flags):
    defaults = dict(
        organiser=organiser,
        all_events=True,
        can_change_event_settings=True,
        can_change_submissions=True,
    )
    team = SimpleNamespace(**{**defaults, **flags}, members=_DummyM2M(), limit_events=_DummyM2M())
    team.members.add(user)
    organiser.teams._teams.append(team)
    user.teams._teams.append(team)
    return team


def _spy_event(mocker, event):
    save = mocker.patch.object(event, "save")
    img = mocker.patch.object(event, "process_image")
    return save, img


# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===


def test_V2_021_BB_01(event, user, mocker):
    _control_team(user, event.organiser)
    deadline = event.cfp.deadline
    teams = event.organiser.teams.count()
    save, img = _spy_event(mocker, event)
    domain.post_create_event(event, user=user, deadline=None, display_settings=None)
    assert event.cfp.deadline == deadline
    event.cfp.save.assert_not_called()
    save.assert_not_called()
    img.assert_not_called()
    assert event.organiser.teams.count() == teams


def test_V2_021_BB_02(event, user, mocker):
    event.timezone = "Europe/Berlin"
    event.tz = ZoneInfo("Europe/Berlin")
    event.logo = "logo.png"
    event.display_settings = {"header_pattern": ""}
    _control_team(user, event.organiser, can_change_submissions=False)
    save, img = _spy_event(mocker, event)
    domain.post_create_event(
        event,
        user=user,
        deadline=dt.datetime(2027, 1, 1, 12, 0),
        display_settings={"header_pattern": "topo", "imprint_url": ""},
    )
    assert event.cfp.deadline == dt.datetime(2027, 1, 1, 12, 0, tzinfo=event.tz)
    event.cfp.save.assert_called_once_with()
    assert event.display_settings == {"header_pattern": "topo"}
    save.assert_called_once_with(update_fields=["display_settings"])
    img.assert_called_once_with("logo")
    team = event.organiser.teams.get(name=f"Team {event.name}")
    assert team.can_change_event_settings and team.can_change_submissions
    assert user in team.members.all()
    assert event in team.limit_events.all()


def test_V2_021_BB_03(event, user, mocker):
    other_organiser = SimpleNamespace(pk=2, teams=_DummyTeamQuery())
    _control_team(user, other_organiser)
    before = dict(event.display_settings)
    teams = event.organiser.teams.count()
    save, _ = _spy_event(mocker, event)
    domain.post_create_event(
        event, user=user, display_settings={"header_pattern": "", "imprint_url": None}
    )
    assert event.display_settings == before
    save.assert_not_called()
    assert event.organiser.teams.count() == teams + 1
    team = event.organiser.teams.get(name=f"Team {event.name}")
    assert user in team.members.all()


def test_V2_021_BB_04(event, user):
    event.timezone = "Europe/Berlin"
    event.tz = ZoneInfo("Europe/Berlin")
    _control_team(user, event.organiser)
    deadline = event.cfp.deadline
    with pytest.raises(TypeError):
        domain.post_create_event(event, user=user, deadline="2027-01-01")
    assert event.cfp.deadline == deadline
    event.cfp.save.assert_not_called()


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


def test_V2_021_BB_05(event, user, mocker):
    _control_team(user, event.organiser)
    before = dict(event.display_settings)
    save, _ = _spy_event(mocker, event)
    domain.post_create_event(
        event, user=user, display_settings={"header_pattern": "", "imprint_url": None}
    )
    assert event.display_settings == before
    save.assert_not_called()


def test_V2_021_BB_06(event, user, mocker):
    _control_team(user, event.organiser)
    event.display_settings = {"header_pattern": ""}
    save, _ = _spy_event(mocker, event)
    domain.post_create_event(
        event, user=user, display_settings={"header_pattern": "topo", "imprint_url": None}
    )
    assert event.display_settings["header_pattern"] == "topo"
    save.assert_called_once_with(update_fields=["display_settings"])


def test_V2_021_BB_07(event, user, mocker):
    _control_team(user, event.organiser)
    event.display_settings = {"header_pattern": ""}
    save, _ = _spy_event(mocker, event)
    domain.post_create_event(
        event,
        user=user,
        display_settings={"header_pattern": "topo", "imprint_url": "https://example.org"},
    )
    assert event.display_settings["header_pattern"] == "topo"
    assert event.display_settings["imprint_url"] == "https://example.org"
    save.assert_called_once_with(update_fields=["display_settings"])
```
