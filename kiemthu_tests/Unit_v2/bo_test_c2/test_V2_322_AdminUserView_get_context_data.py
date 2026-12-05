from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.orga.views import admin as admin_module
from pretalx.orga.views.admin import AdminUserView


def test_v2_322_c2_branch_true_detail(monkeypatch):
    """Phủ nhánh L198->L199 (True): self.action == 'detail'."""
    parent_cls = AdminUserView.__mro__[1]
    monkeypatch.setattr(parent_cls, "get_context_data", lambda self, **kw: {"parent": 1})
    monkeypatch.setattr(admin_module, "pending_email_expired", MagicMock(return_value=False))

    filtered_qs = MagicMock()
    filtered_qs.select_related.return_value = ["s1"]
    unscoped_qs = MagicMock()
    unscoped_qs.filter.return_value = filtered_qs
    sub_objects = MagicMock()
    sub_objects.with_scopes_disabled.return_value = unscoped_qs
    monkeypatch.setattr(admin_module, "Submission", SimpleNamespace(objects=sub_objects))

    teams_mgr = MagicMock()
    teams_mgr.prefetch_related.return_value = ["t1"]
    view = AdminUserView.__new__(AdminUserView)
    view.action = "detail"
    view.object = SimpleNamespace(teams=teams_mgr)
    view.history_tablist = {"log": "Log"}

    result = view.get_context_data()

    assert result["parent"] == 1
    assert result["pending_email_expired"] is False
    assert result["teams"] == ["t1"]
    assert result["submissions"] == ["s1"]
    assert result["history_with_objects"] is True
    assert result["history_show_event"] is True
    assert "log" in result["tablist"]


def test_v2_322_c2_branch_false_non_detail(monkeypatch):
    """Phủ nhánh L198->L215 (False): self.action != 'detail'."""
    parent_cls = AdminUserView.__mro__[1]
    monkeypatch.setattr(parent_cls, "get_context_data", lambda self, **kw: {"parent": 1})
    pending_mock = MagicMock()
    monkeypatch.setattr(admin_module, "pending_email_expired", pending_mock)

    view = AdminUserView.__new__(AdminUserView)
    view.action = "update"

    result = view.get_context_data()

    assert result == {"parent": 1}
    pending_mock.assert_not_called()
