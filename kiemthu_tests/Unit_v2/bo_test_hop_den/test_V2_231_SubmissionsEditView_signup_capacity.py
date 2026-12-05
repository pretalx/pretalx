"""V2-231 (SubmissionsEditView.signup_capacity) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.signup_enabled, self.object.effective_signup_capacity
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.cfp.views.user import SubmissionsEditView

pytestmark = pytest.mark.unit

def _make_view(signup_enabled, effective_signup_capacity):
    view = SubmissionsEditView()
    view.__dict__["signup_enabled"] = signup_enabled
    view.object = SimpleNamespace(effective_signup_capacity=effective_signup_capacity)
    return view

def test_V2_231_BB_01_signup_disabled_returns_none():
    view = _make_view(signup_enabled=False, effective_signup_capacity=50)
    assert view.signup_capacity is None

def test_V2_231_BB_02_signup_enabled_returns_integer_capacity():
    view = _make_view(signup_enabled=True, effective_signup_capacity=50)
    assert view.signup_capacity == 50

def test_V2_231_BB_03_signup_enabled_returns_none_when_unlimited():
    view = _make_view(signup_enabled=True, effective_signup_capacity=None)
    assert view.signup_capacity is None
