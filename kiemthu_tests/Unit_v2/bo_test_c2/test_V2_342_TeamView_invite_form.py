# V2-342 (TeamView.invite_form) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.orga.views import organiser as organiser_views
from pretalx.orga.views.organiser import TeamView

pytestmark = pytest.mark.unit


def test_c2_branch_L103_to_L104_true_invalid_action(monkeypatch):
    """Phủ nhánh L103->L104 (Đúng) do self.action không thuộc ('update', 'detail')."""
    form_cls = MagicMock()
    monkeypatch.setattr(organiser_views, "TeamInviteForm", form_cls)

    view = TeamView()
    view.action = "list"
    view.object = SimpleNamespace(pk=1)
    view.request = SimpleNamespace(method="GET", POST={})

    assert view.invite_form is None
    form_cls.assert_not_called()


def test_c2_branch_L103_to_L104_true_no_object(monkeypatch):
    """Phủ nhánh L103->L104 (Đúng) do self.object là None."""
    form_cls = MagicMock()
    monkeypatch.setattr(organiser_views, "TeamInviteForm", form_cls)

    view = TeamView()
    view.action = "update"
    view.object = None
    view.request = SimpleNamespace(method="POST", POST={"form": "invite"})

    assert view.invite_form is None
    form_cls.assert_not_called()


def test_c2_branch_L103_to_L105_false_bound_and_unbound(monkeypatch):
    """Phủ nhánh L103->L105 (Sai) cho cả is_bound=True và is_bound=False."""
    bound_sentinel = object()
    unbound_sentinel = object()
    form_cls = MagicMock(side_effect=[bound_sentinel, unbound_sentinel])
    monkeypatch.setattr(organiser_views, "TeamInviteForm", form_cls)

    post_data = {"form": "invite"}
    view_bound = TeamView()
    view_bound.action = "update"
    view_bound.object = SimpleNamespace(pk=1)
    view_bound.request = SimpleNamespace(method="POST", POST=post_data)
    assert view_bound.invite_form is bound_sentinel

    view_unbound = TeamView()
    view_unbound.action = "detail"
    view_unbound.object = SimpleNamespace(pk=1)
    view_unbound.request = SimpleNamespace(method="GET", POST={})
    assert view_unbound.invite_form is unbound_sentinel

    assert form_cls.call_args_list[0].args == (post_data,)
    assert form_cls.call_args_list[0].kwargs == {"prefix": "invite"}
    assert form_cls.call_args_list[1].args == (None,)
    assert form_cls.call_args_list[1].kwargs == {"prefix": "invite"}
