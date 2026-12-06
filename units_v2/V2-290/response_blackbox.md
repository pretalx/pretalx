# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-290` (`remove_team_member`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/event/domain/team.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_290_remove_team_member.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số token API hoạt động khớp bộ lọc (member.api_tokens) | Số lượng phần tử (bước nhảy 1) | 2 token | 0 (biên dưới, không thể < 0), 1 (cận biên dưới), 2 (cận biên trên của 1) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Nhóm quyền (team), Thành viên bị xóa (member), Người thực hiện (actor).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Nhóm quyền (team) | P1: Đối tượng nhóm hợp lệ có danh sách thành viên, hàm ghi nhật ký và danh sách sự kiện | không có |
| Thành viên bị xóa (member) | P1: Đối tượng người dùng hợp lệ có mã, tên hiển thị, email và tập token API | không có |
| Người thực hiện (actor) | P1: Đối tượng người dùng thực hiện thao tác xóa | không có |
| Số token API hoạt động khớp bộ lọc (member.api_tokens) | P1: Rỗng (0 token khớp, không gọi cập nhật token); P2: Có từ 1 token khớp trở lên (cập nhật sự kiện cho từng token) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-290-BB-01` | Phân hoạch | team: P1; member: P1; actor: P1; member.api_tokens: P1 | member.api_tokens.active().filter(...) trả về [] | remove_team_member(team=team, member=member, actor=actor) | Xóa member khỏi team.members; ghi log 'pretalx.team.remove_member' đúng actor và data; không gọi update_token_events; trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-290-BB-02` | Phân hoạch | team: P1; member: P1; actor: P1; member.api_tokens: P2 | member.api_tokens.active().filter(...) trả về [token1, token2] | remove_team_member(team=team, member=member, actor=actor) | Xóa member, ghi log đúng actor và data; gọi update_token_events cho token1 và token2; trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-290-BB-03` | Biên | số token khớp = 0 (biên dưới, không thể < 0) | member.api_tokens.active().filter(...) trả về [] | remove_team_member(team=team, member=member, actor=actor) | update_token_events không được gọi (0 lần); trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-290-BB-04` | Cận biên | số token khớp = 1 (cận biên dưới) | member.api_tokens.active().filter(...) trả về [token1] | remove_team_member(team=team, member=member, actor=actor) | update_token_events được gọi đúng 1 lần với token1; trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-290-BB-05` | Cận biên | số token khớp = 2 (cận biên trên của 1) | member.api_tokens.active().filter(...) trả về [token1, token2] | remove_team_member(team=team, member=member, actor=actor) | update_token_events được gọi 2 lần với token1, token2; trả về None | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_290_remove_team_member.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_290_remove_team_member.py
"""V2-290 (remove_team_member) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): Số token API hoạt động khớp bộ lọc (member.api_tokens)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): team, member, actor
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock, call
from pretalx.event.domain import team as team_domain
from pretalx.event.domain.team import remove_team_member

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _make_actors(tokens):
    active_qs = MagicMock()
    active_qs.filter.return_value = tokens
    api_tokens = MagicMock()
    api_tokens.active.return_value = active_qs

    team = SimpleNamespace(
        members=MagicMock(),
        log_action=MagicMock(),
        events=[SimpleNamespace(pk=1)],
    )
    member = SimpleNamespace(
        code="USR001",
        email="member@example.com",
        get_display_name=lambda: "Alice",
        api_tokens=api_tokens,
    )
    actor = SimpleNamespace(code="ACT001")
    return team, member, actor

def test_V2_290_BB_01_remove_member_without_tokens(monkeypatch):
    """V2-290-BB-01: 0 token khớp -> xóa thành viên, ghi log, không cập nhật token."""
    update_mock = MagicMock()
    monkeypatch.setattr(team_domain, "update_token_events", update_mock)
    team, member, actor = _make_actors([])

    result = remove_team_member(team=team, member=member, actor=actor)

    assert result is None
    team.members.remove.assert_called_once_with(member)
    team.log_action.assert_called_once_with(
        "pretalx.team.remove_member",
        person=actor,
        orga=True,
        data={"code": "USR001", "name": "Alice", "email": "member@example.com"},
    )
    update_mock.assert_not_called()

def test_V2_290_BB_02_remove_member_with_tokens(monkeypatch):
    """V2-290-BB-02: có token khớp -> gọi update_token_events cho từng token."""
    update_mock = MagicMock()
    monkeypatch.setattr(team_domain, "update_token_events", update_mock)
    t1, t2 = SimpleNamespace(pk=1), SimpleNamespace(pk=2)
    team, member, actor = _make_actors([t1, t2])

    result = remove_team_member(team=team, member=member, actor=actor)

    assert result is None
    team.members.remove.assert_called_once_with(member)
    team.log_action.assert_called_once()
    assert update_mock.call_args_list == [call(t1), call(t2)]

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_actors_bva(tokens):
    active_qs = MagicMock()
    active_qs.filter.return_value = tokens
    api_tokens = MagicMock()
    api_tokens.active.return_value = active_qs
    team = SimpleNamespace(members=MagicMock(), log_action=MagicMock(), events=[])
    member = SimpleNamespace(
        code="USR002",
        email="bva@example.com",
        get_display_name=lambda: "Bob",
        api_tokens=api_tokens,
    )
    actor = SimpleNamespace(code="ACT002")
    return team, member, actor

def test_V2_290_BB_03_boundary_zero_tokens(monkeypatch):
    """V2-290-BB-03 (Biên): 0 token khớp."""
    update_mock = MagicMock()
    monkeypatch.setattr(team_domain, "update_token_events", update_mock)
    team, member, actor = _make_actors_bva([])

    assert remove_team_member(team=team, member=member, actor=actor) is None
    update_mock.assert_not_called()

def test_V2_290_BB_04_near_boundary_one_token(monkeypatch):
    """V2-290-BB-04 (Cận biên): 1 token khớp."""
    update_mock = MagicMock()
    monkeypatch.setattr(team_domain, "update_token_events", update_mock)
    t1 = SimpleNamespace(pk=11)
    team, member, actor = _make_actors_bva([t1])

    assert remove_team_member(team=team, member=member, actor=actor) is None
    update_mock.assert_called_once_with(t1)

def test_V2_290_BB_05_near_boundary_two_tokens(monkeypatch):
    """V2-290-BB-05 (Cận biên): 2 token khớp."""
    update_mock = MagicMock()
    monkeypatch.setattr(team_domain, "update_token_events", update_mock)
    t1, t2 = SimpleNamespace(pk=21), SimpleNamespace(pk=22)
    team, member, actor = _make_actors_bva([t1, t2])

    assert remove_team_member(team=team, member=member, actor=actor) is None
    assert update_mock.call_args_list == [call(t1), call(t2)]
```
