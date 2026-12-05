# V2-340 (ComposeMailBaseView.handle_task_success) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.utils.translation import override

from pretalx.orga.views import mails as mails_views
from pretalx.orga.views.mails import ComposeMailBaseView

pytestmark = pytest.mark.unit


def test_v2_340_c2_branch_true_has_render_failures(monkeypatch):
    """Nhánh C2: L449→L450 (Đúng) - render_failures truthy -> gọi messages.warning."""
    view = ComposeMailBaseView()
    req = SimpleNamespace()
    super_mock = MagicMock()
    warn_mock = MagicMock()

    monkeypatch.setattr(
        ComposeMailBaseView.__mro__[1], "handle_task_success", super_mock, raising=False
    )
    monkeypatch.setattr(mails_views.messages, "warning", warn_mock)

    with override("en"):
        view.handle_task_success(req, {"render_failures": 2})

    super_mock.assert_called_once_with(req, {"render_failures": 2})
    warn_mock.assert_called_once_with(
        req,
        "Could not generate 2 emails, most likely because their sessions have not been scheduled yet.",
    )


def test_v2_340_c2_branch_false_no_render_failures(monkeypatch):
    """Nhánh C2: L449→thoát hàm (Sai) - render_failures == 0 -> không gọi messages.warning."""
    view = ComposeMailBaseView()
    req = SimpleNamespace()
    super_mock = MagicMock()
    warn_mock = MagicMock()

    monkeypatch.setattr(
        ComposeMailBaseView.__mro__[1], "handle_task_success", super_mock, raising=False
    )
    monkeypatch.setattr(mails_views.messages, "warning", warn_mock)

    view.handle_task_success(req, {})

    super_mock.assert_called_once_with(req, {})
    warn_mock.assert_not_called()
