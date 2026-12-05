"""V2-138 (BaseCfPStep.get_prev_applicable) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self._previous` (chuỗi bước trước) & `is_applicable(request)` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace

from pretalx.cfp.flow.base import BaseCfPStep


class _Step(BaseCfPStep):
    def __init__(self, applicable=True, previous=None):
        super().__init__(event=SimpleNamespace())
        self._applicable = applicable
        if previous is not None:
            self._previous = previous

    def is_applicable(self, request):
        return self._applicable


def test_V2_138_BB_01_no_previous_attribute():
    step = _Step()
    assert step.get_prev_applicable(SimpleNamespace()) is None


def test_V2_138_BB_02_direct_previous_is_applicable():
    prev1 = _Step(applicable=True)
    step = _Step(previous=prev1)
    assert step.get_prev_applicable(SimpleNamespace()) is prev1


def test_V2_138_BB_03_skips_inapplicable_previous_recursively():
    prev2 = _Step(applicable=True)
    prev1 = _Step(applicable=False, previous=prev2)
    step = _Step(previous=prev1)
    assert step.get_prev_applicable(SimpleNamespace()) is prev2


def test_V2_138_BB_04_all_previous_inapplicable_returns_none():
    prev2 = _Step(applicable=False)
    prev1 = _Step(applicable=False, previous=prev2)
    step = _Step(previous=prev1)
    assert step.get_prev_applicable(SimpleNamespace()) is None
