# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-287` (`create_organiser_with_team`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/event/domain/organiser.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_287_create_organiser_with_team.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số người dùng thêm vào nhóm (users) | Số lượng phần tử (bước nhảy 1) | 2 người dùng | 0 (biên dưới, không thể < 0), 1 (cận biên dưới), 2 (cận biên trên của 1) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Tên đơn vị tổ chức (name), Mã đường dẫn đơn vị (slug).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Tên đơn vị tổ chức (name) | P1: Chuỗi tên hợp lệ vượt qua kiểm tra dữ liệu | P2: Chuỗi rỗng hoặc không hợp lệ (ném ValidationError) |
| Mã đường dẫn đơn vị (slug) | P1: Chuỗi mã hợp lệ vượt qua kiểm tra dữ liệu | P2: Chuỗi mã rỗng hoặc sai định dạng (ném ValidationError) |
| Danh sách người dùng (users) | P1: Danh sách có từ 1 người dùng trở lên; P2: Danh sách rỗng []; P3: Không truyền (mặc định None, kỳ vọng tạo nhóm rỗng) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-287-BB-01` | Phân hoạch | name: P1; slug: P1; users: P1 | Stub transaction.Atomic, Organiser, Team.objects.create | create_organiser_with_team(name='PyCon', slug='pycon', users=[u1, u2]) | Gọi full_clean(), save(), tạo team 'Team PyCon' với 3 quyền True, thêm u1, u2, trả về (organiser, team) | Đúng như kết quả mong đợi | **Pass** |
| `V2-287-BB-02` | Phân hoạch | name: P1; slug: P1; users: P2 | Stub transaction.Atomic, Organiser, Team.objects.create | create_organiser_with_team(name='PyCon', slug='pycon', users=[]) | Tạo organiser & team, team.members.add không được gọi, trả về (organiser, team) | Đúng như kết quả mong đợi | **Pass** |
| `V2-287-BB-03` | Phân hoạch | name: P1; slug: P1; users: P3 (None mặc định) | Stub transaction.Atomic, Organiser, Team.objects.create | create_organiser_with_team(name='PyCon', slug='pycon') | Mong đợi tạo organiser & team với 0 thành viên; thực tế ném TypeError: 'NoneType' object is not iterable [NGHI LỖI: tham số mặc định users=None không được kiểm tra trước vòng lặp for user in users] | Fail (NGHI LỖI: tham số mặc định users=None gây TypeError tại vòng lặp for user in users) | **Fail** |
| `V2-287-BB-07` | Phân hoạch | name: P2 (không hợp lệ); slug: P1; users: P2 | Stub transaction.Atomic, Organiser (full_clean ném ValidationError khi name rỗng), Team.objects.create | create_organiser_with_team(name='', slug='pycon', users=[]) | Ném ValidationError, không gọi organiser.save() và không tạo Team | Đúng như kết quả mong đợi | **Pass** |
| `V2-287-BB-08` | Phân hoạch | name: P1; slug: P2 (không hợp lệ); users: P2 | Stub transaction.Atomic, Organiser (full_clean ném ValidationError khi slug sai định dạng), Team.objects.create | create_organiser_with_team(name='PyCon', slug='invalid slug', users=[]) | Ném ValidationError, không gọi organiser.save() và không tạo Team | Đúng như kết quả mong đợi | **Pass** |
| `V2-287-BB-04` | Biên | len(users) == 0 (biên dưới, không thể < 0) | Stub transaction.Atomic, Organiser, Team.objects.create | users = [] | team.members.add gọi 0 lần; trả về (organiser, team) | Đúng như kết quả mong đợi | **Pass** |
| `V2-287-BB-05` | Cận biên | len(users) == 1 (cận biên dưới) | Stub transaction.Atomic, Organiser, Team.objects.create | users = [u1] | team.members.add gọi 1 lần với u1; trả về (organiser, team) | Đúng như kết quả mong đợi | **Pass** |
| `V2-287-BB-06` | Cận biên | len(users) == 2 (cận biên trên của 1) | Stub transaction.Atomic, Organiser, Team.objects.create | users = [u1, u2] | team.members.add gọi 2 lần lần lượt với u1, u2; trả về (organiser, team) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_287_create_organiser_with_team.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_287_create_organiser_with_team.py
"""V2-287 (create_organiser_with_team) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): users
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): name, slug, `name`, `slug`
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from django.core.exceptions import ValidationError
from django.db import transaction
import pretalx.event.domain.organiser as org_mod
from pretalx.event.domain.organiser import create_organiser_with_team

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _stub_deps(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: None)

    created_orgs = []

    class FakeOrganiser:
        def __init__(self, *, name, slug):
            self.name = name
            self.slug = slug
            self.full_clean = MagicMock()
            self.save = MagicMock()
            created_orgs.append(self)

    created_teams = []

    def fake_create_team(**kwargs):
        added = []
        team = SimpleNamespace(
            kwargs=kwargs,
            added=added,
            members=SimpleNamespace(add=MagicMock(side_effect=added.append)),
        )
        created_teams.append(team)
        return team

    monkeypatch.setattr(org_mod, "Organiser", FakeOrganiser)
    monkeypatch.setattr(
        org_mod, "Team", SimpleNamespace(objects=SimpleNamespace(create=fake_create_team))
    )
    return created_orgs, created_teams

def test_V2_287_BB_01_creates_organiser_team_and_adds_users(monkeypatch):
    _stub_deps(monkeypatch)
    u1, u2 = SimpleNamespace(id=1), SimpleNamespace(id=2)

    organiser, team = create_organiser_with_team(
        name="PyCon", slug="pycon", users=[u1, u2]
    )

    assert organiser.name == "PyCon"
    assert organiser.slug == "pycon"
    organiser.full_clean.assert_called_once_with()
    organiser.save.assert_called_once_with()
    assert team.kwargs == {
        "organiser": organiser,
        "name": "Team PyCon",
        "can_create_events": True,
        "can_change_teams": True,
        "can_change_organiser_settings": True,
    }
    assert team.added == [u1, u2]

def test_V2_287_BB_02_creates_organiser_team_with_empty_users(monkeypatch):
    _stub_deps(monkeypatch)

    organiser, team = create_organiser_with_team(name="PyCon", slug="pycon", users=[])

    organiser.full_clean.assert_called_once_with()
    organiser.save.assert_called_once_with()
    assert team.added == []
    team.members.add.assert_not_called()

# NGHI LỖI: tham số mặc định users=None gây TypeError tại vòng lặp for user in users
def test_V2_287_BB_03_default_users_none_should_create_empty_team(monkeypatch):
    _stub_deps(monkeypatch)

    organiser, team = create_organiser_with_team(name="PyCon", slug="pycon")

    assert organiser.slug == "pycon"
    assert team.added == []

def test_V2_287_BB_07_invalid_name_raises_validation_error(monkeypatch):
    created_orgs, created_teams = _stub_deps(monkeypatch)
    orig_init = org_mod.Organiser.__init__

    def init_with_validation(self, *, name, slug):
        orig_init(self, name=name, slug=slug)
        if not name:
            self.full_clean.side_effect = ValidationError("Name is required")

    monkeypatch.setattr(org_mod.Organiser, "__init__", init_with_validation)

    with pytest.raises(ValidationError):
        create_organiser_with_team(name="", slug="pycon", users=[])

    created_orgs[0].save.assert_not_called()
    assert created_teams == []

def test_V2_287_BB_08_invalid_slug_raises_validation_error(monkeypatch):
    created_orgs, created_teams = _stub_deps(monkeypatch)
    orig_init = org_mod.Organiser.__init__

    def init_with_validation(self, *, name, slug):
        orig_init(self, name=name, slug=slug)
        if " " in slug or not slug:
            self.full_clean.side_effect = ValidationError("Invalid slug")

    monkeypatch.setattr(org_mod.Organiser, "__init__", init_with_validation)

    with pytest.raises(ValidationError):
        create_organiser_with_team(name="PyCon", slug="invalid slug", users=[])

    created_orgs[0].save.assert_not_called()
    assert created_teams == []

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _stub_deps_bva(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: None)

    class FakeOrganiser:
        def __init__(self, *, name, slug):
            self.name = name
            self.slug = slug
            self.full_clean = MagicMock()
            self.save = MagicMock()

    def fake_create_team(**kwargs):
        added = []
        return SimpleNamespace(
            kwargs=kwargs,
            added=added,
            members=SimpleNamespace(add=MagicMock(side_effect=added.append)),
        )

    monkeypatch.setattr(org_mod, "Organiser", FakeOrganiser)
    monkeypatch.setattr(
        org_mod, "Team", SimpleNamespace(objects=SimpleNamespace(create=fake_create_team))
    )

@pytest.mark.parametrize(
    "user_count",
    [0, 1, 2],
    ids=["V2-287-BB-04", "V2-287-BB-05", "V2-287-BB-06"],
)
def test_create_organiser_with_team_users_loop_boundaries(monkeypatch, user_count):
    _stub_deps_bva(monkeypatch)
    users = [SimpleNamespace(id=i) for i in range(user_count)]

    organiser, team = create_organiser_with_team(
        name="Org", slug="org", users=users
    )

    assert organiser.name == "Org"
    assert team.added == users
    assert team.members.add.call_count == user_count
```
