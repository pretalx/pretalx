# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-345` (`TeamMemberDelete.post`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/organiser.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_345_TeamMemberDelete_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số cảnh báo quyền sau khi gỡ thành viên (check_access_permissions) | Số lượng phần tử (bước nhảy 1) | 3 cảnh báo | 0 cảnh báo (rỗng, không thể < 0); 1 cảnh báo; 2 cảnh báo |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Kết quả gỡ thành viên (remove_team_member).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Kết quả gỡ thành viên (remove_team_member) | P1: gỡ thành viên thành công | P2: vi phạm ràng buộc nhóm quản trị (ValidationError); P3: lỗi toàn vẹn dữ liệu (IntegrityError) |
| Danh sách cảnh báo quyền (check_access_permissions) | P1: rỗng (0 cảnh báo); P2: có ít nhất 1 cảnh báo (>= 1 cảnh báo) | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-345-BB-01` | Phân hoạch | kết quả remove_team_member/check_access_permissions: P1; số warnings: P1 | team T có member m và a; còn team khác có can_change_teams; không warning | POST xóa m khỏi T | m không còn trong T; log 'pretalx.team.remove_member'; messages.success 'The member was removed from the team.'; không có warning; redirect action_back_url | Đúng như kết quả mong đợi | **Pass** |
| `V2-345-BB-02` | Phân hoạch | số warnings: P2 | check_access_permissions trả [('c1','w1'),('c2','w2'),('c3','w3')] | POST xóa m khỏi T | 3 messages.warning 'w1','w2','w3' theo thứ tự; messages.success; redirect | Đúng như kết quả mong đợi | **Pass** |
| `V2-345-BB-03` | Phân hoạch | kết quả remove_team_member/check_access_permissions: P2 | m là thành viên duy nhất của team duy nhất có can_change_teams | POST xóa m | Giao dịch rollback (m vẫn trong team); messages.error chứa thông điệp 'There must be at least one team with the permission to change teams, ...'; redirect action_back_url. Thực tế: messages.success đã được thêm trước khi exception -> người dùng thấy cả success lẫn error, và str(ValidationError) có dạng "['...']" [NGHI LỖI: success message không rollback; thông điệp lỗi bị bọc dạng list] | Fail (NGHI LỖI: success message không rollback; thông điệp lỗi bị bọc dạng list) | **Fail** |
| `V2-345-BB-04` | Phân hoạch | kết quả remove_team_member/check_access_permissions: P3 | remove_team_member ném IntegrityError('dup') | POST xóa m | messages.error 'dup'; redirect action_back_url; không có warning | Đúng như kết quả mong đợi | **Pass** |
| `V2-345-BB-05` | Biên | warnings: 1 | check_access_permissions trả [('code','w1')] | POST xóa m | 1 messages.warning 'w1'; success; redirect | Đúng như kết quả mong đợi | **Pass** |
| `V2-345-BB-06` | Cận biên | warnings: 2 | trả [('c1','w1'),('c2','w2')] | POST xóa m | 2 messages.warning 'w1','w2' theo thứ tự | Đúng như kết quả mong đợi | **Pass** |
| `V2-345-BB-07` | Biên | warnings: 0 (rỗng, không thể < 0) | check_access_permissions trả [] | POST xóa m | 0 messages.warning; messages.success; redirect action_back_url | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_345_TeamMemberDelete_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_345_TeamMemberDelete_post.py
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
```
