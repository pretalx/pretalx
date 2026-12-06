"""V2-345 (TeamMemberDelete.post) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): check_access_permissions(self.request.organiser)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): remove_team_member
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.test import RequestFactory

from pretalx.orga.views import organiser as organiser_views
from pretalx.orga.views.organiser import TeamMemberDelete

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

REMOVED = "The member was removed from the team."


def _setup_view(monkeypatch, *, warnings=(), remove_error=None, perm_error=None):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *args: None)

    recorded = {"success": [], "warning": [], "error": [], "removed": []}
    monkeypatch.setattr(
        organiser_views.messages,
        "success",
        lambda req, msg: recorded["success"].append(str(msg)),
    )
    monkeypatch.setattr(
        organiser_views.messages,
        "warning",
        lambda req, msg: recorded["warning"].append(str(msg)),
    )
    monkeypatch.setattr(
        organiser_views.messages,
        "error",
        lambda req, msg: recorded["error"].append(str(msg)),
    )

    def fake_remove(*, team, member, actor):
        if remove_error is not None:
            raise remove_error
        recorded["removed"].append((team, member, actor))

    def fake_check_access(organiser):
        if perm_error is not None:
            raise perm_error
        return list(warnings)

    monkeypatch.setattr(organiser_views, "remove_team_member", fake_remove)
    monkeypatch.setattr(organiser_views, "check_access_permissions", fake_check_access)

    team = SimpleNamespace(pk=10, orga_urls=SimpleNamespace(base="/orga/teams/10/"))
    member = SimpleNamespace(pk=20)
    actor = SimpleNamespace(pk=30)
    request = RequestFactory().post("/orga/teams/10/delete/20/")
    request.user = actor
    request.organiser = SimpleNamespace(pk=1)

    view = TeamMemberDelete()
    view.team = team
    view.member = member
    view.request = request
    return view, team, member, actor, recorded


def test_V2_345_BB_01(monkeypatch):
    view, team, member, actor, recorded = _setup_view(monkeypatch)
    response = view.post(view.request)
    assert recorded["removed"] == [(team, member, actor)]
    assert recorded["success"] == [REMOVED]
    assert recorded["warning"] == []
    assert response.status_code == 302
    assert response.url == team.orga_urls.base


@pytest.mark.parametrize(
    "warnings",
    [[("c1", "w1"), ("c2", "w2"), ("c3", "w3")]],
    ids=["V2-345-BB-02"],
)
def test_team_member_delete_warnings(monkeypatch, warnings):
    view, team, __, __, recorded = _setup_view(monkeypatch, warnings=warnings)
    response = view.post(view.request)
    assert recorded["warning"] == [w for __, w in warnings]
    assert recorded["success"] == [REMOVED]
    assert response.url == team.orga_urls.base


# NGHI LỖI: success message không rollback; thông điệp lỗi bị bọc dạng list
def test_V2_345_BB_03(monkeypatch):
    perm_error = ValidationError(
        "There must be at least one team with the permission to change teams, "
        "as otherwise nobody can create new teams or grant permissions to existing teams."
    )
    view, team, __, __, recorded = _setup_view(monkeypatch, perm_error=perm_error)
    response = view.post(view.request)
    errors = recorded["error"]
    assert len(errors) == 1
    assert errors[0].startswith(
        "There must be at least one team with the permission to change teams"
    )
    assert recorded["success"] == []
    assert response.url == team.orga_urls.base


def test_V2_345_BB_04(monkeypatch):
    view, team, __, __, recorded = _setup_view(
        monkeypatch, remove_error=IntegrityError("dup")
    )
    response = view.post(view.request)
    assert recorded["error"] == ["dup"]
    assert recorded["warning"] == []
    assert response.url == team.orga_urls.base


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


@pytest.mark.parametrize(
    "warnings",
    [[], [("code", "w1")], [("c1", "w1"), ("c2", "w2")]],
    ids=["V2-345-BB-07", "V2-345-BB-05", "V2-345-BB-06"],
)
def test_team_member_delete_warnings_bva(monkeypatch, warnings):
    view, team, __, __, recorded = _setup_view(monkeypatch, warnings=warnings)
    response = view.post(view.request)
    assert recorded["warning"] == [w for __, w in warnings]
    assert recorded["success"] == [REMOVED]
    assert response.url == team.orga_urls.base
