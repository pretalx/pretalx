"""V2-224 (BaseCfPStep.get_prev_url) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.get_prev_applicable(request) (bước trước khả dụng với request)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
