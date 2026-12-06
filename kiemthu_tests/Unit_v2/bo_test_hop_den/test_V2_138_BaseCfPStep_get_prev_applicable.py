"""V2-138 (BaseCfPStep.get_prev_applicable) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): độ dài chuỗi bước trước (self._previous)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): trạng thái khả dụng bước trước (is_applicable), request
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from pretalx.cfp.flow.base import BaseCfPStep

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

class _Step_bva(BaseCfPStep):
    def __init__(self, applicable=True, previous=None):
        super().__init__(event=SimpleNamespace())
        self._applicable = applicable
        self._previous = previous

    def is_applicable(self, request):
        return self._applicable

def test_V2_138_BB_05_boundary_depth_0():
    step = _Step_bva(previous=None)
    assert step.get_prev_applicable(SimpleNamespace()) is None

def test_V2_138_BB_06_near_boundary_depth_1():
    s1 = _Step_bva(applicable=True, previous=None)
    step = _Step_bva(previous=s1)
    assert step.get_prev_applicable(SimpleNamespace()) is s1

def test_V2_138_BB_07_near_boundary_depth_2():
    s2 = _Step_bva(applicable=True, previous=None)
    s1 = _Step_bva(applicable=False, previous=s2)
    step = _Step_bva(previous=s1)
    assert step.get_prev_applicable(SimpleNamespace()) is s2
