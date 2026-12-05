# V2-279 (OrgaCRUDView.get_generic_permission_object) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from pretalx.common.views.generic import OrgaCRUDView

pytestmark = pytest.mark.unit


def test_c2_branch_event_true():
    # Phủ nhánh L818→L819 (Đúng)
    event = SimpleNamespace(slug="demo")
    view = SimpleNamespace(event=event, request=SimpleNamespace())

    assert OrgaCRUDView.get_generic_permission_object(view) is event


def test_c2_branch_event_false_with_organiser():
    # Phủ nhánh L818→L820 (Sai) khi request có organiser
    organiser = SimpleNamespace(slug="org")
    view = SimpleNamespace(event=None, request=SimpleNamespace(organiser=organiser))

    assert OrgaCRUDView.get_generic_permission_object(view) is organiser


def test_c2_branch_event_false_without_organiser():
    # Phủ nhánh L818→L820 (Sai) khi request không có organiser
    view = SimpleNamespace(event=None, request=SimpleNamespace())

    assert OrgaCRUDView.get_generic_permission_object(view) is None
