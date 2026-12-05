"""V2-322 (AdminUserView.get_context_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.action, **kwargs
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from pretalx.orga.views import admin as admin_module

from pretalx.orga.views.admin import AdminUserView

def test_v2_322_bb_01_action_detail(monkeypatch):
    parent_cls = AdminUserView.__mro__[1]
    monkeypatch.setattr(parent_cls, "get_context_data", lambda self, **kw: dict(kw))

    pending_mock = MagicMock(return_value=True)
    monkeypatch.setattr(admin_module, "pending_email_expired", pending_mock)

    selected_subs = ["sub1"]
    filtered_qs = MagicMock()
    filtered_qs.select_related.return_value = selected_subs
    unscoped_qs = MagicMock()
    unscoped_qs.filter.return_value = filtered_qs
    sub_objects = MagicMock()
    sub_objects.with_scopes_disabled.return_value = unscoped_qs
    monkeypatch.setattr(admin_module, "Submission", SimpleNamespace(objects=sub_objects))

    prefetched_teams = ["team1"]
    teams_mgr = MagicMock()
    teams_mgr.prefetch_related.return_value = prefetched_teams
    user_obj = SimpleNamespace(teams=teams_mgr)

    view = AdminUserView.__new__(AdminUserView)
    view.action = "detail"
    view.object = user_obj
    view.history_tablist = {"history": "History"}

    result = view.get_context_data(extra=1)

    assert result["extra"] == 1
    assert result["pending_email_expired"] is True
    assert result["teams"] == prefetched_teams
    assert result["submissions"] == selected_subs
    assert set(result["tablist"].keys()) == {"teams", "submissions", "history"}
    assert result["history_with_objects"] is True
    assert result["history_show_event"] is True

    pending_mock.assert_called_once_with(user_obj)
    teams_mgr.prefetch_related.assert_called_once_with(
        "organiser", "limit_events", "organiser__events"
    )
    unscoped_qs.filter.assert_called_once_with(speakers__user=user_obj)
    filtered_qs.select_related.assert_called_once_with("event")

def test_v2_322_bb_02_action_list(monkeypatch):
    parent_cls = AdminUserView.__mro__[1]
    monkeypatch.setattr(parent_cls, "get_context_data", lambda self, **kw: {"base": True})
    pending_mock = MagicMock()
    monkeypatch.setattr(admin_module, "pending_email_expired", pending_mock)

    view = AdminUserView.__new__(AdminUserView)
    view.action = "list"

    result = view.get_context_data()

    assert result == {"base": True}
    pending_mock.assert_not_called()

def test_v2_322_bb_03_action_none(monkeypatch):
    parent_cls = AdminUserView.__mro__[1]
    monkeypatch.setattr(parent_cls, "get_context_data", lambda self, **kw: dict(kw))
    pending_mock = MagicMock()
    monkeypatch.setattr(admin_module, "pending_email_expired", pending_mock)

    view = AdminUserView.__new__(AdminUserView)
    view.action = None

    result = view.get_context_data(k="v")

    assert result == {"k": "v"}
    pending_mock.assert_not_called()
