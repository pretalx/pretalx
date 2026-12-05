from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.cfp.flow.base import BaseCfPStep


def test_V2_138_C2_branch_L67_false_no_previous():
    """Phủ nhánh L67->thoát hàm (if previous_step: Sai)."""
    step = SimpleNamespace()
    assert BaseCfPStep.get_prev_applicable(step, SimpleNamespace()) is None


def test_V2_138_C2_branch_L67_true_L68_true():
    """Phủ nhánh L67->L68 (Đúng) và L68->L69 (if not previous_step.is_applicable: Đúng)."""
    req = SimpleNamespace()
    target = SimpleNamespace(name="earlier")
    prev = SimpleNamespace(
        is_applicable=MagicMock(return_value=False),
        get_prev_applicable=MagicMock(return_value=target),
    )
    step = SimpleNamespace(_previous=prev)
    assert BaseCfPStep.get_prev_applicable(step, req) is target
    prev.is_applicable.assert_called_once_with(req)
    prev.get_prev_applicable.assert_called_once_with(req)


def test_V2_138_C2_branch_L67_true_L68_false():
    """Phủ nhánh L67->L68 (Đúng) và L68->L70 (if not previous_step.is_applicable: Sai)."""
    req = SimpleNamespace()
    prev = SimpleNamespace(
        is_applicable=MagicMock(return_value=True),
        get_prev_applicable=MagicMock(),
    )
    step = SimpleNamespace(_previous=prev)
    assert BaseCfPStep.get_prev_applicable(step, req) is prev
    prev.is_applicable.assert_called_once_with(req)
    prev.get_prev_applicable.assert_not_called()
