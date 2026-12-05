# V2-224 (BaseCfPStep.get_prev_url) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.cfp.flow.base import BaseCfPStep

pytestmark = pytest.mark.unit


def test_v2_224_c2_branch_l74_true_prev_exists():
    """Nhánh L74->L75 (Đúng): prev truthy -> trả về prev.get_step_url(request, query={'draft': False})."""
    captured = {}

    def get_step_url(request, query):
        captured["call"] = (request, query)
        return "/prev-step/"

    prev = SimpleNamespace(get_step_url=get_step_url)
    step = SimpleNamespace(get_prev_applicable=lambda req: prev)
    req = SimpleNamespace()

    result = BaseCfPStep.get_prev_url(step, req)

    assert result == "/prev-step/"
    assert captured["call"] == (req, {"draft": False})


def test_v2_224_c2_branch_l74_false_prev_none():
    """Nhánh L74->thoát hàm (Sai): prev là None -> trả về None."""
    step = SimpleNamespace(get_prev_applicable=lambda req: None)

    result = BaseCfPStep.get_prev_url(step, SimpleNamespace())

    assert result is None
