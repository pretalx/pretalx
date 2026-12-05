# V2-331 (AccessCodeView.get_form_kwargs) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.orga.views.cfp import AccessCodeView

pytestmark = pytest.mark.unit


def test_v2_331_c2_branch_true_track_found(monkeypatch):
    """Nhánh C2: L778→L781 (Đúng) - có track trong GET và tìm thấy trong event.tracks."""
    track_obj = SimpleNamespace(pk=1)
    view = AccessCodeView()
    view.request = SimpleNamespace(
        GET={"track": "1"},
        event=SimpleNamespace(
            tracks=SimpleNamespace(
                filter=MagicMock(return_value=SimpleNamespace(first=lambda: track_obj))
            )
        ),
    )
    monkeypatch.setattr(
        AccessCodeView.__mro__[1], "get_form_kwargs", lambda self: {}, raising=False
    )

    kwargs = view.get_form_kwargs()
    assert kwargs["initial"]["tracks"] == [track_obj]


def test_v2_331_c2_branch_false_no_track_in_get(monkeypatch):
    """Nhánh C2: L778→L783 (Sai) - điều kiện 1 của and là False (không có track)."""
    view = AccessCodeView()
    filter_mock = MagicMock()
    view.request = SimpleNamespace(
        GET={},
        event=SimpleNamespace(tracks=SimpleNamespace(filter=filter_mock)),
    )
    monkeypatch.setattr(
        AccessCodeView.__mro__[1],
        "get_form_kwargs",
        lambda self: {"k": 1},
        raising=False,
    )

    assert view.get_form_kwargs() == {"k": 1}
    filter_mock.assert_not_called()


def test_v2_331_c2_branch_false_track_not_found(monkeypatch):
    """Nhánh C2: L778→L783 (Sai) - điều kiện 1 True nhưng điều kiện 2 False (.first() is None)."""
    view = AccessCodeView()
    view.request = SimpleNamespace(
        GET={"track": "404"},
        event=SimpleNamespace(
            tracks=SimpleNamespace(
                filter=MagicMock(return_value=SimpleNamespace(first=lambda: None))
            )
        ),
    )
    monkeypatch.setattr(
        AccessCodeView.__mro__[1],
        "get_form_kwargs",
        lambda self: {"k": 2},
        raising=False,
    )

    assert view.get_form_kwargs() == {"k": 2}
