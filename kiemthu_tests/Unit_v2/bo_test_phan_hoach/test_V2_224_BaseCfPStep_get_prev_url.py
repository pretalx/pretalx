"""V2-224 (BaseCfPStep.get_prev_url) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.get_prev_applicable(request)` (bước trước khả dụng với `request`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-224 (BaseCfPStep.get_prev_url) — Bộ test Hộp đen (Phân hoạch)
from types import SimpleNamespace

import pytest

from pretalx.cfp.flow.base import BaseCfPStep

pytestmark = pytest.mark.unit


def test_v2_224_bb_01_has_prev_step_returns_step_url():
    seen = {}

    def fake_get_step_url(request, query=None):
        seen["request"] = request
        seen["query"] = query
        return "/demo/submit/info/?draft=False"

    prev_step = SimpleNamespace(get_step_url=fake_get_step_url)
    step = SimpleNamespace(get_prev_applicable=lambda req: prev_step)
    request = SimpleNamespace(path="/demo/submit/questions/")

    result = BaseCfPStep.get_prev_url(step, request)

    assert result == "/demo/submit/info/?draft=False"
    assert seen == {"request": request, "query": {"draft": False}}


def test_v2_224_bb_02_no_prev_step_returns_none():
    step = SimpleNamespace(get_prev_applicable=lambda req: None)
    request = SimpleNamespace(path="/demo/submit/info/")

    result = BaseCfPStep.get_prev_url(step, request)

    assert result is None
