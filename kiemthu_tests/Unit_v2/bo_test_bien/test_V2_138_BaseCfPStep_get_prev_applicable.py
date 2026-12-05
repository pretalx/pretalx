"""V2-138 (BaseCfPStep.get_prev_applicable) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self._previous` (chuỗi bước trước) & `is_applicable(request)` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from types import SimpleNamespace

from pretalx.cfp.flow.base import BaseCfPStep


class _Step(BaseCfPStep):
    def __init__(self, applicable=True, previous=None):
        super().__init__(event=SimpleNamespace())
        self._applicable = applicable
        self._previous = previous

    def is_applicable(self, request):
        return self._applicable


def test_V2_138_BB_05_boundary_depth_0():
    step = _Step(previous=None)
    assert step.get_prev_applicable(SimpleNamespace()) is None


def test_V2_138_BB_06_near_boundary_depth_1():
    s1 = _Step(applicable=True, previous=None)
    step = _Step(previous=s1)
    assert step.get_prev_applicable(SimpleNamespace()) is s1


def test_V2_138_BB_07_near_boundary_depth_2():
    s2 = _Step(applicable=True, previous=None)
    s1 = _Step(applicable=False, previous=s2)
    step = _Step(previous=s1)
    assert step.get_prev_applicable(SimpleNamespace()) is s2
