# V2-282 (has_event_access_perm) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
import pretalx.common.views.mixins as mixins_mod
from pretalx.common.views.mixins import has_event_access_perm

pytestmark = pytest.mark.unit


def test_c2_branch_request_user_has_perm_true(monkeypatch):
    # Phủ nhánh L154→L155 (Đúng)
    get_user = MagicMock()
    monkeypatch.setattr(mixins_mod, "get_event_access_user", get_user)
    req = SimpleNamespace(user=SimpleNamespace(has_perm=lambda p, o: True))

    assert has_event_access_perm(req, "perm", "obj") is True
    get_user.assert_not_called()


def test_c2_branch_request_user_has_perm_false_fallback_cases(monkeypatch):
    # Phủ nhánh L154→L156 (Sai) với cả 3 tình huống biểu thức logic dòng 157
    req = SimpleNamespace(user=SimpleNamespace(has_perm=lambda p, o: False))

    monkeypatch.setattr(mixins_mod, "get_event_access_user", lambda r: None)
    assert has_event_access_perm(req, "perm", "obj") is False

    monkeypatch.setattr(
        mixins_mod,
        "get_event_access_user",
        lambda r: SimpleNamespace(has_perm=lambda p, o: False),
    )
    assert has_event_access_perm(req, "perm", "obj") is False

    monkeypatch.setattr(
        mixins_mod,
        "get_event_access_user",
        lambda r: SimpleNamespace(has_perm=lambda p, o: True),
    )
    assert has_event_access_perm(req, "perm", "obj") is True
